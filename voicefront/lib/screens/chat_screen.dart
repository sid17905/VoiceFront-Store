import 'dart:async';
import 'dart:convert';
import 'dart:math';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../services/account_manager.dart';
import '../services/copy.dart';
import '../services/voicefront_backend_service.dart';
import '../widgets/settings_drawer.dart';
import '../widgets/storefront_result_card.dart';
import 'draft_screen.dart';
import 'webview_screen.dart';

const languages = {'en': 'English', 'hi': 'हिन्दी', 'mr': 'मराठी'};

class ChatScreen extends StatefulWidget {
  const ChatScreen({
    super.key,
    required this.locale,
    required this.onLocaleChanged,
    this.storage,
  });
  final String locale;
  final ValueChanged<String> onLocaleChanged;
  final DraftStore? storage;

  @override
  State<ChatScreen> createState() => _ChatScreenState();
}

class _ChatScreenState extends State<ChatScreen> with WidgetsBindingObserver {
  static const _recorder = MethodChannel('voicefront/recorder');
  static const _briefLimit = 4000;
  final _input = TextEditingController();
  late final _storage = widget.storage ?? DraftStore();
  final _versions = <StorefrontVersion>[];
  final _messages = <(bool, String)>[];
  Map<String, dynamic>? _draft;
  List<String> _issues = [];
  String _pageLanguage = 'en';
  String? _busy;
  String? _operatorKey;
  String? _notice;
  String? _requestId;
  Timer? _recordingTimer;
  bool _recording = false;
  bool _startInterrupted = false;
  bool _ready = false;
  bool _storageError = false;

  VoiceFrontCopy get copy => VoiceFrontCopy(widget.locale);

  bool get _recordingSupported =>
      !kIsWeb && defaultTargetPlatform == TargetPlatform.android;

  String _newRequestId() =>
      '${DateTime.now().microsecondsSinceEpoch.toRadixString(16)}-${Random.secure().nextInt(1 << 30).toRadixString(16)}';

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    _load();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    // A permission prompt makes the app inactive. Android onStop actually
    // discards the recording, so cancel the timer only when backgrounded.
    if (state != AppLifecycleState.paused &&
        state != AppLifecycleState.detached) {
      return;
    }
    if (!_recording && _busy != 'record') return;
    _recordingTimer?.cancel();
    if (_recording) _recorder.invokeMethod<void>('stop').ignore();
    setState(() {
      _startInterrupted = _busy == 'record';
      _recording = false;
      _notice = 'recordingInterrupted';
    });
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    _recordingTimer?.cancel();
    if (_recording) _recorder.invokeMethod<void>('stop').ignore();
    _input.dispose();
    super.dispose();
  }

  Future<void> _load() async {
    try {
      final data = await _storage.load();
      if (!mounted) return;
      final draft = data['draft'];
      if (draft != null) {
        if (DraftStore.validDraft(draft)) {
          _draft = draft as Map<String, dynamic>;
        } else {
          _storageError = true;
        }
      }
      final storedLanguage = data['pageLanguage'];
      _pageLanguage =
          storedLanguage is String && languages.containsKey(storedLanguage)
          ? storedLanguage
          : widget.locale;
      final issues = data['issues'] ?? [];
      if (issues is List && issues.every((field) => field is String)) {
        _issues = List<String>.from(issues);
      } else {
        _storageError = true;
      }
      // Keep readable history even if one saved record is damaged.
      final ids = <String>{};
      for (final value in data['versions'] as List? ?? []) {
        try {
          if (value is! Map<String, dynamic>) throw const FormatException();
          final version = StorefrontVersion.fromJson(value);
          if (!ids.add(version.id)) throw const FormatException();
          _versions.add(version);
        } on FormatException {
          _storageError = true;
        }
      }
    } catch (_) {
      _storageError = true;
    } finally {
      if (mounted) setState(() => _ready = true);
    }
  }

  Future<void> _save() async {
    try {
      await _storage.save({
        'draft': _draft,
        'pageLanguage': _pageLanguage,
        'issues': _issues,
        'versions': _versions.map((version) => version.toJson()).toList(),
      });
      if (mounted && _storageError) setState(() => _storageError = false);
    } catch (_) {
      if (mounted) setState(() => _storageError = true);
    }
  }

  Future<void> _send() async {
    final brief = _input.text.trim();
    if (brief.isEmpty || _busy != null) return;
    final requestId = _newRequestId();
    setState(() {
      _busy = 'extract';
      _notice = null;
      _messages.add((true, brief));
    });
    try {
      final result = await VoiceFrontBackendService.extractStorefront(
        brief,
        widget.locale,
        requestId,
      );
      if (!mounted) return;
      final spec = result['storefront_spec'] as Map<String, dynamic>;
      if (!DraftStore.validDraft(spec)) {
        throw const BackendException(502, errorCode: 'INVALID_RESPONSE');
      }
      final invalid = result['invalid_fields'] as List? ?? [];
      setState(() {
        _draft = spec;
        _requestId = requestId;
        _issues = invalid.map((issue) => issue['field'] as String).toList();
        // A fallback placeholder needs a real name. Keep a proposed name
        // when extraction only asked the merchant to confirm it.
        if (_issues.contains('shop_name') &&
            const {'Storefront', 'Retail Store'}.contains(spec['shop_name'])) {
          spec['shop_name'] = '';
        }
        _pageLanguage = widget.locale;
        _input.clear();
      });
      await _save();
    } catch (error) {
      if (mounted) setState(() => _notice = _requestNotice(error));
    } finally {
      if (mounted) setState(() => _busy = null);
    }
  }

  Future<void> _record() async {
    if (_recording) {
      await _finishRecording();
      return;
    }
    if (!_recordingSupported) {
      setState(() => _notice = 'recordingUnsupported');
      return;
    }
    setState(() {
      _busy = 'record';
      _startInterrupted = false;
      _notice = null;
    });
    try {
      await _recorder.invokeMethod<void>('start');
      if (!mounted || _startInterrupted) {
        _recorder.invokeMethod<void>('stop').ignore();
        return;
      }
      setState(() => _recording = true);
      _recordingTimer = Timer(const Duration(seconds: 30), _finishRecording);
    } catch (error) {
      if (mounted && !_startInterrupted) {
        setState(() => _notice = _recordingNotice(error));
      }
    } finally {
      if (mounted) setState(() => _busy = null);
    }
  }

  String _recordingNotice(Object error) {
    if (error is MissingPluginException) return 'recordingUnsupported';
    if (error is PlatformException) {
      switch (error.code) {
        case 'permission':
        case 'permission_denied':
          return 'microphonePermission';
        case 'busy':
          return 'recordingBusy';
        case 'empty':
          return 'recordingEmpty';
        case 'interrupted':
          return 'recordingInterrupted';
        case 'audio':
        case 'no_recording':
          return 'recordingUnavailable';
      }
    }
    return 'microphone';
  }

  // Choose only local copy. The server message can contain private details.
  String _requestNotice(Object error, {bool publishing = false}) {
    if (error is! BackendException) return 'error';
    return switch (error.errorCode) {
      'INSECURE_API_HOST' || 'CLIENT_INVALID_API_CONFIG' => 'apiConfig',
      'CLIENT_UNREACHABLE' => publishing ? 'publishUnknown' : 'connection',
      'PUBLISH_NOT_CONFIGURED' || 'AUTH_NOT_CONFIGURED' => 'publishConfig',
      'PUBLISH_BUNDLE_NOT_FOUND' || 'QA_VERSION_NOT_FOUND' => 'missingVersion',
      'PUBLISH_QA_UNAVAILABLE' || 'PUBLISH_QA_NOT_PASSED' => 'qaRequired',
      'PUBLISH_S3_FAILED' => 'publishUnknown',
      'INVALID_RESPONSE' => publishing ? 'publishUnknown' : 'invalidResponse',
      _ => switch (error.statusCode) {
        400 || 422 => 'checkInput',
        401 || 403 => 'keyRejected',
        404 => publishing ? 'missingVersion' : 'apiConfig',
        408 || 504 => publishing ? 'publishUnknown' : 'timeout',
        409 => 'qaRequired',
        413 => 'tooLarge',
        429 => 'rateLimit',
        >= 500 => 'serviceUnavailable',
        _ => 'error',
      },
    };
  }

  String _transcriptionNotice(Object error) {
    if (error is PlatformException || error is MissingPluginException) {
      return _recordingNotice(error);
    }
    if (error is BackendException) {
      if (error.errorCode == 'CLIENT_UNREACHABLE') return 'connection';
      if (error.errorCode == 'CLIENT_INVALID_API_CONFIG') return 'apiConfig';
      if (error.statusCode == 503 ||
          error.errorCode == 'ASR_SIMULATOR_MODE' ||
          error.errorCode == 'ASR_INVALID_RESPONSE') {
        return 'asrUnavailable';
      }
      if (error.statusCode == 422) return 'noSpeech';
      if (error.statusCode == 400) return 'asrError';
      return _requestNotice(error);
    }
    return 'asrError';
  }

  Future<void> _finishRecording() async {
    if (!_recording) return;
    _recordingTimer?.cancel();
    setState(() {
      _recording = false;
      _busy = 'transcribe';
    });
    try {
      final bytes = await _recorder.invokeMethod<Uint8List>('stop');
      if (!mounted) return;
      if (bytes == null || bytes.length <= 44) {
        throw PlatformException(
          code: 'empty',
          message: 'The recording was empty.',
        );
      }
      final transcript = await VoiceFrontBackendService.transcribe(
        bytes,
        widget.locale,
        _newRequestId(),
      );
      if (!mounted) return;
      final brief = _input.text;
      final gap = brief.isEmpty || brief.trimRight() != brief ? '' : ' ';
      final combined = '$brief$gap${transcript.trim()}';
      if (combined.runes.length > _briefLimit) {
        setState(() => _notice = 'tooLarge');
        return;
      }
      _input.value = TextEditingValue(
        text: combined,
        selection: TextSelection.collapsed(offset: combined.length),
      );
      setState(() => _notice = 'transcript');
    } catch (error) {
      if (mounted) setState(() => _notice = _transcriptionNotice(error));
    } finally {
      if (mounted) setState(() => _busy = null);
    }
  }

  Future<void> _edit({
    required Map<String, dynamic> spec,
    required String locale,
    List<String> issues = const [],
  }) async {
    final result = await Navigator.of(context).push<DraftEdit>(
      MaterialPageRoute(
        // Keep QA and publish notices on the previous route, even if a
        // request finishes while the merchant is editing.
        builder: (_) => ScaffoldMessenger(
          child: DraftScreen(
            spec: spec,
            locale: locale,
            copy: copy,
            issues: issues,
          ),
        ),
      ),
    );
    if (!mounted || result == null) return;
    setState(() {
      _draft = result.spec;
      _pageLanguage = result.locale;
      _issues = result.issues;
    });
    await _save();
    if (mounted && result.generate) await _render();
  }

  void _checkNewPage(RenderedPage page) {
    if (_versions.any((item) => item.id == page.version)) {
      throw const BackendException(502, errorCode: 'INVALID_RESPONSE');
    }
  }

  Future<void> _render() async {
    final draft = _draft;
    if (draft == null || _busy != null) return;
    // Copies nested maps so a later editor cannot change a stored version.
    final spec = jsonDecode(jsonEncode(draft)) as Map<String, dynamic>;
    final locale = _pageLanguage;
    final requestId = _requestId ?? _newRequestId();
    setState(() {
      _busy = 'render';
      _notice = null;
    });
    try {
      final page = await VoiceFrontBackendService.generateLayout(
        spec,
        locale,
        requestId,
      );
      if (!mounted) return;
      _checkNewPage(page);
      final version = StorefrontVersion(
        id: page.version,
        html: page.html,
        spec: spec,
        locale: locale,
      );
      setState(() {
        _versions.insert(0, version);
        _busy = null;
      });
      _save().ignore();
      await _audit(version, requestId: requestId);
    } catch (error) {
      if (mounted) {
        setState(() {
          _notice = _requestNotice(error);
          _busy = null;
        });
      }
    }
  }

  Future<void> _audit(
    StorefrontVersion version, {
    bool repair = false,
    String? requestId,
  }) async {
    if (version.busy) return;
    setState(() {
      version.auditing = true;
      version.auditFailed = false;
    });
    try {
      final result = await VoiceFrontBackendService.runQa(
        version.id,
        requestId ?? _newRequestId(),
        repair: repair,
      );
      if (!mounted) return;
      final repaired = result.repairedPage;
      final report = result.report;
      if (repaired != null) _checkNewPage(repaired);
      setState(() {
        if (repaired == null) {
          version.report = report;
        } else {
          _versions.insert(
            0,
            StorefrontVersion(
              id: repaired.version,
              html: repaired.html,
              spec:
                  jsonDecode(jsonEncode(version.spec)) as Map<String, dynamic>,
              locale: version.locale,
              report: report,
            ),
          );
        }
      });
      await _save();
    } catch (error) {
      if (mounted) {
        setState(() {
          version.auditFailed = true;
          version.report = null;
        });
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text(copy.text(_requestNotice(error)))),
        );
        await _save();
      }
    } finally {
      if (mounted) setState(() => version.auditing = false);
    }
  }

  Future<String?> _askForKey() async {
    String? key;
    return showDialog<String>(
      context: context,
      builder: (context) => AlertDialog(
        scrollable: true,
        title: Text(copy.text('publish')),
        content: TextField(
          autofocus: true,
          decoration: InputDecoration(labelText: copy.text('key')),
          obscureText: true,
          autocorrect: false,
          enableSuggestions: false,
          onChanged: (value) => key = value.trim(),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: Text(copy.text('cancel')),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(context, key),
            child: Text(copy.text('publish')),
          ),
        ],
      ),
    );
  }

  Future<String?> _publish(StorefrontVersion version) async {
    if (!version.canPublish) return null;
    setState(() => version.publishing = true);
    final requestId = _newRequestId();
    try {
      String url;
      try {
        url = await VoiceFrontBackendService.publish(
          version.id,
          requestId,
          apiKey: _operatorKey,
        );
      } on BackendException catch (error) {
        if (error.statusCode != 401 || !mounted) rethrow;
        _operatorKey = null;
        VoiceFrontBackendService.requireKeyTransport();
        final key = await _askForKey();
        if (!mounted ||
            key == null ||
            key.isEmpty ||
            !version.passed ||
            version.auditing) {
          return null;
        }
        url = await VoiceFrontBackendService.publish(
          version.id,
          requestId,
          apiKey: key,
        );
        if (mounted) _operatorKey = key;
      }
      if (!mounted) return null;
      setState(() => version.url = url);
      await _save();
      return url;
    } catch (error) {
      // Publish checks the stored bytes again. Its gate supersedes a local pass.
      if (mounted &&
          error is BackendException &&
          (error.statusCode == 409 ||
              error.statusCode == 404 ||
              error.errorCode == 'PUBLISH_QA_UNAVAILABLE')) {
        setState(() {
          version.auditFailed = true;
          version.report = null;
        });
        await _save();
      }
      if (mounted) {
        final notice = _requestNotice(error, publishing: true);
        ScaffoldMessenger.of(context)
            .showSnackBar(SnackBar(content: Text(copy.text(notice))));
      }
      return null;
    } finally {
      if (mounted) setState(() => version.publishing = false);
    }
  }

  void _preview(StorefrontVersion version) {
    Navigator.of(context).push(
      MaterialPageRoute(
        builder: (_) => StorefrontPreviewScreen(
          version: version,
          copy: copy,
          onPublish: version.canPublish ? () => _publish(version) : null,
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final locked = !_ready || _busy != null || _recording;
    return Scaffold(
      appBar: AppBar(
        titleSpacing: 0,
        title: const Text('VoiceFront Store'),
        actions: [
          PopupMenuButton<String>(
            tooltip: copy.text('appLanguage'),
            icon: const Icon(Icons.language),
            initialValue: widget.locale,
            enabled: !locked,
            onSelected: widget.onLocaleChanged,
            itemBuilder: (_) => languages.entries
                .map(
                  (language) => PopupMenuItem(
                    value: language.key,
                    child: Text(language.value),
                  ),
                )
                .toList(),
          ),
          IconButton(
            tooltip: copy.text('new'),
            icon: const Icon(Icons.add_comment_outlined),
            onPressed: locked
                ? null
                : () {
                    setState(() {
                      _draft = null;
                      _issues = [];
                      _messages.clear();
                      _input.clear();
                      _requestId = null;
                      _notice = null;
                    });
                    _save().ignore();
                  },
          ),
        ],
      ),
      drawer: VoiceFrontDrawer(
        versions: _versions,
        copy: copy,
        onOpen: (version) {
          Navigator.pop(context);
          _preview(version);
        },
      ),
      body: SafeArea(
        top: false,
        child: LayoutBuilder(
          builder: (context, bounds) => Column(
            children: [
              Expanded(child: _history(locked)),
              if (_notice != null || _storageError)
                ConstrainedBox(
                  constraints: BoxConstraints(maxHeight: bounds.maxHeight * .4),
                  child: SingleChildScrollView(
                    primary: false,
                    padding: const EdgeInsets.symmetric(horizontal: 16),
                    child: Column(
                      children: [
                        if (_notice != null) _message(_notice!),
                        if (_storageError) _message('storage'),
                      ],
                    ),
                  ),
                ),
              if (_busy != null)
                Semantics(
                  container: true,
                  liveRegion: true,
                  child: LinearProgressIndicator(
                    semanticsLabel: copy.text(_busy!),
                  ),
                ),
              // Keep the send button reachable above the keyboard even with
              // a multi-line brief and enlarged text.
              ConstrainedBox(
                constraints: BoxConstraints(maxHeight: bounds.maxHeight / 2),
                child: _composer(locked),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _message(String key) => Semantics(
    container: true,
    liveRegion: true,
    child: Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Text(copy.text(key)),
    ),
  );

  Widget _history(bool locked) {
    final draft = _draft;
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        if (draft == null && _messages.isEmpty)
          Text(
            copy.text('describe'),
            style: Theme.of(context).textTheme.titleLarge,
          ),
        for (final message in _messages)
          Align(
            alignment: message.$1
                ? Alignment.centerRight
                : Alignment.centerLeft,
            child: Card(
              child: Padding(
                padding: const EdgeInsets.all(12),
                child: SelectionArea(child: Text(message.$2)),
              ),
            ),
          ),
        if (draft != null)
          Card(
            child: ListTile(
              title: Text(copy.text('review')),
              subtitle: Text(
                draft['source'] == 'fallback'
                    ? copy.text('fallback')
                    : (draft['shop_name'] as String? ?? ''),
              ),
              trailing: const Icon(Icons.edit_outlined),
              onTap: locked
                  ? null
                  : () => _edit(
                      spec: draft,
                      locale: _pageLanguage,
                      issues: _issues,
                    ),
            ),
          ),
        for (final version in _versions)
          StorefrontResultCard(
            version: version,
            copy: copy,
            onPreview: () => _preview(version),
            onEdit: locked
                ? null
                : () => _edit(spec: version.spec, locale: version.locale),
            onAudit: () => _audit(version),
            onRepair: () => _audit(version, repair: true),
            onPublish: () => _publish(version),
          ),
      ],
    );
  }

  Widget _composer(bool locked) => Padding(
    padding: const EdgeInsets.all(8),
    child: Row(
      children: [
        IconButton(
          icon: Icon(_recording ? Icons.stop_circle_outlined : Icons.mic_none),
          tooltip: copy.text(_recording ? 'stop' : 'record'),
          onPressed: !_ready || _busy != null ? null : _record,
        ),
        Expanded(
          child: TextField(
            controller: _input,
            enabled: !locked,
            minLines: 1,
            maxLines: 4,
            maxLength: _briefLimit,
            decoration: InputDecoration(
              labelText: copy.text('description'),
              counterText: '',
            ),
          ),
        ),
        IconButton(
          icon: const Icon(Icons.send),
          tooltip: copy.text('send'),
          onPressed: locked ? null : _send,
        ),
      ],
    ),
  );
}

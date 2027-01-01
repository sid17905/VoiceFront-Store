import 'dart:async';
import 'dart:convert';
import 'dart:io' show IOException;
import 'dart:typed_data';

import 'package:http/http.dart' as http;
import 'package:http_parser/http_parser.dart';

class BackendException implements Exception {
  const BackendException(this.statusCode, {this.errorCode, this.message});
  final int statusCode;
  final String? errorCode;
  final String? message;
}

class RenderedPage {
  const RenderedPage(this.version, this.html);
  final String version;
  final String html;

  static final _versionId = RegExp(r'^[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}$');

  static bool isValid(Object? id, Object? html) =>
      id is String &&
      _versionId.hasMatch(id) &&
      html is String &&
      html.trim().isNotEmpty;
}

class AuditResult {
  const AuditResult(this.report, this.repairedPage);
  final Map<String, dynamic> report;
  final RenderedPage? repairedPage;

  // Use the same no-critical rule for live responses and saved history.
  static bool validReport(Object? report) {
    if (report is! Map<String, dynamic>) return false;
    final findings = report['violations'];
    final critical = report['critical_violations'];
    final repairs = report['repaired_count'];
    if (findings is! List ||
        report['pass_rule'] != 'no-critical' ||
        critical is! int ||
        report['passed'] != (critical == 0) ||
        repairs is! int ||
        repairs < 0 ||
        report['total_violations'] != findings.length) {
      return false;
    }
    var foundCritical = 0;
    for (final item in findings) {
      if (item is! Map<String, dynamic> ||
          item['rule_id'] is! String ||
          item['severity'] is! String) {
        return false;
      }
      if (item['severity'] == 'critical') foundCritical++;
    }
    return critical == foundCritical;
  }
}

class VoiceFrontBackendService {
  static const supportedLocales = {'en', 'hi', 'mr'};
  // The default reaches the development host from an Android emulator.
  // Desktop builds can use --dart-define=API_HOST=127.0.0.1. For a device
  // supply a reachable host name and --dart-define=API_SCHEME=https.
  static final _host = const String.fromEnvironment(
    'API_HOST',
    defaultValue: '10.0.2.2',
  ).trim().toLowerCase();
  static final _scheme = const String.fromEnvironment(
    'API_SCHEME',
    defaultValue: 'http',
  ).trim().toLowerCase();

  static Uri _uri(int port, String path) {
    final base = Uri.tryParse('$_scheme://$_host');
    if (!const {'http', 'https'}.contains(_scheme) ||
        base == null ||
        base.host.isEmpty ||
        base.hasPort ||
        base.userInfo.isNotEmpty ||
        base.authority != _host ||
        _host.contains('%')) {
      throw const BackendException(400, errorCode: 'CLIENT_INVALID_API_CONFIG');
    }
    return base.replace(port: port, path: path);
  }

  static void requireKeyTransport() {
    if (_scheme != 'https' &&
        !const {'10.0.2.2', '127.0.0.1', 'localhost'}.contains(_host)) {
      throw const BackendException(
        403,
        errorCode: 'INSECURE_API_HOST',
        message: 'API keys require HTTPS except for local or emulator hosts.',
      );
    }
  }

  static BackendException _errorFromResponse(http.Response response) {
    String? errorCode;
    String? message;
    try {
      final decoded = jsonDecode(utf8.decode(response.bodyBytes));
      if (decoded is Map<String, dynamic>) {
        final code = decoded['error_code'];
        final detail = decoded['message'];
        if (code is String && code.isNotEmpty) errorCode = code;
        if (detail is String && detail.isNotEmpty) message = detail;
      }
    } catch (_) {
      // Invalid error JSON must not hide the original HTTP status.
    }
    return BackendException(
      response.statusCode,
      errorCode: errorCode,
      message: message,
    );
  }

  static Map<String, dynamic> _decode(http.Response response) {
    if (response.statusCode != 200) throw _errorFromResponse(response);
    try {
      final decoded = jsonDecode(utf8.decode(response.bodyBytes));
      if (decoded is Map<String, dynamic>) return decoded;
    } catch (_) {
      // Fall through to the explicit malformed-response error.
    }
    throw const BackendException(
      502,
      errorCode: 'INVALID_RESPONSE',
      message: 'The service returned an invalid JSON response.',
    );
  }

  static String _normalizeLocale(String locale) {
    final code = locale.trim().toLowerCase().split(RegExp('[-_]')).first;
    if (supportedLocales.contains(code)) return code;
    throw const BackendException(
      400,
      errorCode: 'CLIENT_UNSUPPORTED_LANGUAGE',
      message: 'Only English, Hindi, and Marathi are supported.',
    );
  }

  static Future<http.Response> _send(
    http.BaseRequest request,
    Duration timeout,
  ) async {
    // The API has fixed routes. Never forward a key or request body elsewhere.
    request.followRedirects = false;
    final client = http.Client();
    try {
      return await client
          .send(request)
          .then(http.Response.fromStream)
          .timeout(timeout);
    } on TimeoutException {
      throw const BackendException(408, errorCode: 'CLIENT_TIMEOUT');
    } on http.ClientException {
      throw const BackendException(503, errorCode: 'CLIENT_UNREACHABLE');
    } on IOException {
      throw const BackendException(503, errorCode: 'CLIENT_UNREACHABLE');
    } finally {
      client.close();
    }
  }

  static Future<http.Response> _post(
    int port,
    String path,
    Map<String, dynamic> data,
    String requestId, {
    Duration timeout = const Duration(seconds: 30),
    Map<String, String> headers = const {},
  }) {
    final request = http.Request('POST', _uri(port, path))
      ..headers.addAll({
        'Content-Type': 'application/json',
        'X-Request-ID': requestId,
        ...headers,
      })
      ..body = jsonEncode(data);
    return _send(request, timeout);
  }

  static Future<String> transcribe(
    Uint8List audio,
    String locale,
    String requestId,
  ) async {
    final language = _normalizeLocale(locale);
    final request =
        http.MultipartRequest('POST', _uri(8001, '/v1/asr/transcribe'))
          ..fields['language'] = language
          ..headers['X-Request-ID'] = requestId
          ..files.add(
            http.MultipartFile.fromBytes(
              'audio_file',
              audio,
              filename: 'recording.wav',
              contentType: MediaType('audio', 'wav'),
            ),
          );
    final response = await _send(request, const Duration(seconds: 50));
    final body = _decode(response);
    if (body['mode'] != 'live') {
      final warning = body['warning'];
      throw BackendException(
        503,
        errorCode: body['mode'] == 'simulator'
            ? 'ASR_SIMULATOR_MODE'
            : 'ASR_INVALID_RESPONSE',
        message: warning is String && warning.isNotEmpty
            ? warning
            : 'Live transcription is unavailable.',
      );
    }
    final transcript = body['transcript'];
    if (transcript is! String) {
      throw const BackendException(
        502,
        errorCode: 'INVALID_RESPONSE',
        message: 'The ASR response did not contain a transcript.',
      );
    }
    if (transcript.trim().isEmpty) throw const BackendException(422);
    return transcript;
  }

  static Future<Map<String, dynamic>> extractStorefront(
    String prompt,
    String locale,
    String requestId,
  ) async {
    final language = _normalizeLocale(locale);
    final body = _decode(
      await _post(8002, '/v1/nlp/extract', {
        'prompt': prompt,
        'language': language,
      }, requestId),
    );
    if (body['storefront_spec'] is! Map<String, dynamic>) {
      throw const BackendException(
        502,
        errorCode: 'INVALID_RESPONSE',
        message: 'The NLP response did not contain a storefront spec.',
      );
    }
    final invalid = body['invalid_fields'];
    if (invalid != null && invalid is! List) {
      throw const BackendException(
        502,
        errorCode: 'INVALID_RESPONSE',
        message: 'The NLP response contained malformed invalid fields.',
      );
    }
    if (invalid is List) {
      for (final item in invalid) {
        if (item is! Map<String, dynamic> ||
            item['field'] is! String ||
            item['reason'] is! String) {
          throw const BackendException(
            502,
            errorCode: 'INVALID_RESPONSE',
            message: 'The NLP response contained malformed invalid fields.',
          );
        }
      }
    }
    return body;
  }

  static Future<RenderedPage> generateLayout(
    Map<String, dynamic> spec,
    String locale,
    String requestId,
  ) async {
    final language = _normalizeLocale(locale);
    final response = await _post(
      8003,
      '/v1/layout/generate',
      spec,
      requestId,
      headers: {'Accept-Language': language},
    );
    final body = _decode(response);
    final version = response.headers['x-storefront-version']?.trim();
    final html = body['html'];
    if (version == null ||
        html is! String ||
        !RenderedPage.isValid(version, html)) {
      throw const BackendException(
        502,
        errorCode: 'INVALID_RESPONSE',
        message: 'The layout response was missing its version or HTML.',
      );
    }
    return RenderedPage(version, html);
  }

  static Future<AuditResult> runQa(
    String version,
    String requestId, {
    bool repair = false,
  }) async {
    final response = await _post(
      8004,
      '/v1/qa/run',
      {'version_id': version, 'auto_repair': repair},
      requestId,
      // A repair may run a second full browser audit of the candidate.
      timeout: const Duration(seconds: 120) * (repair ? 2 : 1),
    );
    final body = _decode(response);
    final report = body['qa_report'];
    if (report is! Map<String, dynamic> || !AuditResult.validReport(report)) {
      throw const BackendException(
        502,
        errorCode: 'INVALID_RESPONSE',
        message: 'The QA response did not match the report contract.',
      );
    }
    final repairId = response.headers['x-storefront-version']?.trim();
    final html = body['repaired_html'];
    // A repair may leave critical violations, in which case status is FAILED.
    final repaired = report['repaired_count'] != 0;
    final expectedStatus = report['passed'] == false
        ? 'FAILED'
        : repaired
        ? 'REPAIRED'
        : 'PASSED';
    if (body['status'] != expectedStatus ||
        (repaired
            ? !repair ||
                  repairId == version ||
                  !RenderedPage.isValid(repairId, html)
            : repairId != null || html != null)) {
      throw const BackendException(
        502,
        errorCode: 'INVALID_RESPONSE',
        message: 'The QA status and repair metadata did not match the report.',
      );
    }
    return AuditResult(
      report,
      repaired ? RenderedPage(repairId!, html as String) : null,
    );
  }

  static Future<String> publish(
    String version,
    String requestId, {
    String? apiKey,
  }) async {
    final key = apiKey?.trim() ?? '';
    if (key.isNotEmpty) requireKeyTransport();
    final response = await _post(
      8005,
      '/v1/publish',
      {'version_id': version},
      requestId,
      headers: {if (key.isNotEmpty) 'X-API-Key': key},
      timeout: const Duration(seconds: 190),
    );
    final liveUrl = publishedUrl(version, _decode(response)['live_url']);
    if (liveUrl == null) {
      throw const BackendException(
        502,
        errorCode: 'INVALID_RESPONSE',
        message: 'The publish URL did not match the requested version.',
      );
    }
    return liveUrl;
  }

  // Restored history must satisfy the same version contract as a fresh reply.
  static String? publishedUrl(String version, Object? value) {
    final uri = value is String ? Uri.tryParse(value) : null;
    if (uri == null ||
        uri.scheme != 'https' ||
        uri.host.isEmpty ||
        uri.userInfo.isNotEmpty ||
        uri.hasQuery ||
        uri.hasFragment ||
        uri.path != '/storefronts/$version/index.html') {
      return null;
    }
    return uri.toString();
  }
}

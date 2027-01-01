import 'dart:convert';
import 'dart:io';

import 'package:path_provider/path_provider.dart';

import 'voicefront_backend_service.dart';

class StorefrontVersion {
  StorefrontVersion({
    required this.id,
    required this.html,
    required this.spec,
    required this.locale,
    this.report,
    this.url,
  });

  final String id;
  final String html;
  final Map<String, dynamic> spec;
  final String locale;
  Map<String, dynamic>? report;
  String? url;
  bool auditFailed = false;
  bool auditing = false;
  bool publishing = false;

  bool get passed =>
      !auditFailed &&
      report?['passed'] == true &&
      AuditResult.validReport(report);
  bool get busy => auditing || publishing;
  bool get canPublish => !busy && passed;

  factory StorefrontVersion.fromJson(Map<String, dynamic> data) {
    final spec = data['spec'];
    if (!RenderedPage.isValid(data['id'], data['html']) ||
        !DraftStore.validDraft(spec) ||
        spec['shop_name'] is! String ||
        !VoiceFrontBackendService.supportedLocales.contains(data['locale'])) {
      throw const FormatException('Invalid saved version');
    }
    final report = data['report'];
    final invalid =
        data['auditFailed'] == true ||
        (report != null && !AuditResult.validReport(report));
    return StorefrontVersion(
      id: data['id'] as String,
      html: data['html'] as String,
      spec: spec as Map<String, dynamic>,
      locale: data['locale'] as String,
      report: invalid ? null : report as Map<String, dynamic>?,
      url: data['url'] is String ? data['url'] as String : null,
    )..auditFailed = invalid;
  }

  Map<String, dynamic> toJson() => {
    'id': id,
    'html': html,
    'spec': spec,
    'locale': locale,
    'report': report,
    if (auditFailed) 'auditFailed': true,
    'url': url,
  };
}

class DraftStore {
  DraftStore({this.directory});

  final Directory? directory;
  Future<void> _writes = Future.value();

  // Incomplete fields are editable. Wrong container types cannot be opened.
  static bool validDraft(Object? draft) {
    if (draft is! Map<String, dynamic>) return false;
    final products = draft['products'];
    final hours = draft['hours'];
    return (draft['shop_name'] == null || draft['shop_name'] is String) &&
        (draft['location'] == null ||
            draft['location'] is Map<String, dynamic>) &&
        (draft['contact'] == null ||
            draft['contact'] is Map<String, dynamic>) &&
        (hours == null ||
            hours is List && hours.every((line) => line is String)) &&
        (products == null ||
            products is List &&
                products.every(
                  (item) =>
                      item is Map<String, dynamic> &&
                      (item['name'] == null || item['name'] is String),
                ));
  }

  Future<File> _file() async {
    final root = directory ?? await getApplicationDocumentsDirectory();
    return File('${root.path}/voicefront-workspace.json');
  }

  Future<Map<String, dynamic>> load() async {
    await _writes;
    final file = await _file();
    if (!await file.exists()) return {};
    final data = jsonDecode(await file.readAsString());
    if (data is! Map<String, dynamic>) {
      throw const FormatException('Invalid workspace');
    }
    return data;
  }

  Future<void> save(Map<String, dynamic> data) {
    final encoded = jsonEncode(data);
    final write = _writes.then((_) async {
      final file = await _file();
      final temporary = File('${file.path}.tmp');
      await temporary.writeAsString(encoded, flush: true);
      await temporary.rename(file.path);
    });
    // Report errors to this caller without poisoning subsequent writes.
    _writes = write.catchError((Object _) {});
    return write;
  }
}

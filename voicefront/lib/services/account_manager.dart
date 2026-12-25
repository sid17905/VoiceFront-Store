import 'dart:convert';
import 'dart:io';

import 'package:path_provider/path_provider.dart';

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
      report?['passed'] == true && report?['critical_violations'] == 0;

  factory StorefrontVersion.fromJson(Map<String, dynamic> data) =>
      StorefrontVersion(
        id: data['id'] as String,
        html: data['html'] as String,
        spec: data['spec'] as Map<String, dynamic>,
        locale: data['locale'] as String,
        report: data['report'] as Map<String, dynamic>?,
        url: data['url'] as String?,
      );

  Map<String, dynamic> toJson() => {
    'id': id,
    'html': html,
    'spec': spec,
    'locale': locale,
    'report': report,
    'url': url,
  };
}

class DraftStore {
  Future<void> _writes = Future.value();

  Future<File> _file() async {
    final directory = await getApplicationDocumentsDirectory();
    return File('${directory.path}/voicefront-workspace.json');
  }

  Future<Map<String, dynamic>> load() async {
    final file = await _file();
    if (!await file.exists()) return {};
    return jsonDecode(await file.readAsString()) as Map<String, dynamic>;
  }

  Future<void> save(Map<String, dynamic> data) {
    final encoded = jsonEncode(data);
    _writes = _writes.then<void>((_) {}, onError: (Object _) {}).then((
      _,
    ) async {
      final file = await _file();
      final temporary = File('${file.path}.tmp');
      await temporary.writeAsString(encoded, flush: true);
      await temporary.rename(file.path);
    });
    return _writes;
  }
}

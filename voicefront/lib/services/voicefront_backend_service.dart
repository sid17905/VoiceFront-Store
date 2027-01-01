import 'dart:async';
import 'dart:convert';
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
  static const _host = String.fromEnvironment(
    'API_HOST',
    defaultValue: '10.0.2.2',
  );
  static const _scheme = String.fromEnvironment(
    'API_SCHEME',
    defaultValue: 'http',
  );

  static Uri _uri(int port, String path) =>
      Uri(scheme: _scheme, host: _host, port: port, path: path);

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

  static Future<http.Response> _post(
    int port,
    String path,
    Map<String, dynamic> data,
    String requestId, {
    Duration timeout = const Duration(seconds: 30),
    Map<String, String> headers = const {},
  }) => http
      .post(
        _uri(port, path),
        headers: {
          'Content-Type': 'application/json',
          'X-Request-ID': requestId,
          ...headers,
        },
        body: jsonEncode(data),
      )
      .timeout(timeout);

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
    final response = await (() async {
      final sent = await request.send();
      return http.Response.fromStream(sent);
    })().timeout(const Duration(seconds: 50));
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
      timeout: const Duration(seconds: 120),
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
    if (apiKey != null &&
        apiKey.isNotEmpty &&
        _scheme != 'https' &&
        !const {'10.0.2.2', '127.0.0.1', 'localhost'}.contains(_host)) {
      throw const BackendException(
        403,
        errorCode: 'INSECURE_API_HOST',
        message: 'API keys require HTTPS except for local or emulator hosts.',
      );
    }
    final response = await _post(
      8005,
      '/v1/publish',
      {'version_id': version},
      requestId,
      headers: {if (apiKey != null && apiKey.isNotEmpty) 'X-API-Key': apiKey},
      timeout: const Duration(seconds: 190),
    );
    final liveUrl = _decode(response)['live_url'];
    if (liveUrl is! String || liveUrl.trim().isEmpty) {
      throw const BackendException(
        502,
        errorCode: 'INVALID_RESPONSE',
        message: 'The publish response did not contain a live URL.',
      );
    }
    return liveUrl;
  }
}

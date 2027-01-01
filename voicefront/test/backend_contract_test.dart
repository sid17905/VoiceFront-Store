import 'dart:convert';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:voicefront/services/voicefront_backend_service.dart';

http.Response jsonResponse(Object body, {int status = 200, Map<String, String>? headers}) =>
    http.Response(
      jsonEncode(body),
      status,
      headers: {
        'content-type': 'application/json; charset=utf-8',
        ...?headers,
      },
    );

TypeMatcher<BackendException> backendError(int status, String code) =>
    isA<BackendException>()
    .having((error) => error.statusCode, 'statusCode', status)
    .having((error) => error.errorCode, 'errorCode', code);

Uint8List wavFixture() {
  final bytes = Uint8List(46);
  bytes.setRange(0, 4, ascii.encode('RIFF'));
  final data = ByteData.sublistView(bytes);
  data.setUint32(4, 38, Endian.little);
  bytes.setRange(8, 12, ascii.encode('WAVE'));
  bytes.setRange(12, 16, ascii.encode('fmt '));
  data.setUint32(16, 16, Endian.little);
  data.setUint16(20, 1, Endian.little);
  data.setUint16(22, 1, Endian.little);
  data.setUint32(24, 16000, Endian.little);
  data.setUint32(28, 32000, Endian.little);
  data.setUint16(32, 2, Endian.little);
  data.setUint16(34, 16, Endian.little);
  bytes.setRange(36, 40, ascii.encode('data'));
  data.setUint32(40, 2, Endian.little);
  data.setInt16(44, 0, Endian.little);
  return bytes;
}

void main() {
  test('extract request matches the NLP contract and normalizes locale', () async {
    late http.Request captured;
    final response = await http.runWithClient(
      () => VoiceFrontBackendService.extractStorefront(
        'Tea shop',
        'hi-IN',
        'req-nlp',
      ),
      () => MockClient((request) async {
        captured = request;
        return jsonResponse({
          'storefront_spec': {
            'shop_name': 'Tea shop',
            'category': 'food',
            'products': [],
          },
          'is_valid': true,
          'raw_prompt': 'Tea shop',
          'invalid_fields': [],
        });
      }),
    );

    expect(captured.url.path, '/v1/nlp/extract');
    expect(captured.headers['x-request-id'], 'req-nlp');
    expect(jsonDecode(captured.body), {
      'prompt': 'Tea shop',
      'language': 'hi',
    });
    expect(response['storefront_spec']['shop_name'], 'Tea shop');
  });

  test('non-200 error envelope is preserved', () async {
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.extractStorefront('Tea', 'en', 'req-err'),
        () => MockClient((_) async => jsonResponse({
          'error_code': 'EMPTY_PROMPT',
          'message': 'Prompt cannot be empty',
        }, status: 400)),
      ),
      throwsA(
        backendError(400, 'EMPTY_PROMPT').having(
          (error) => error.message,
          'message',
          'Prompt cannot be empty',
        ),
      ),
    );
  });

  test('invalid locale is rejected before an HTTP request', () async {
    var calls = 0;
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.extractStorefront('Tea', 'ta-IN', 'req'),
        () => MockClient((_) async {
          calls += 1;
          return jsonResponse({});
        }),
      ),
      throwsA(backendError(400, 'CLIENT_UNSUPPORTED_LANGUAGE')),
    );
    expect(calls, 0);
  });

  test('layout response requires the version header and requested locale', () async {
    late http.Request captured;
    final page = await http.runWithClient(
      () => VoiceFrontBackendService.generateLayout(
        {'shop_name': 'Tea'},
        'mr_IN',
        'req-layout',
      ),
      () => MockClient((request) async {
        captured = request;
        return jsonResponse(
          {'template_id': 'food', 'html': '<html></html>'},
          headers: {'x-storefront-version': 'version-2'},
        );
      }),
    );

    expect(captured.headers['accept-language'], 'mr');
    expect(page.version, 'version-2');
    expect(page.html, '<html></html>');
  });

  test('QA repaired revision is decoded from the version header', () async {
    final result = await http.runWithClient(
      () => VoiceFrontBackendService.runQa(
        'version-1',
        'req-qa',
        repair: true,
      ),
      () => MockClient((request) async {
        expect(jsonDecode(request.body), {
          'version_id': 'version-1',
          'auto_repair': true,
        });
        return jsonResponse(
          {
            'qa_report': {
              'passed': true,
              'pass_rule': 'no-critical',
              'total_violations': 0,
              'critical_violations': 0,
              'repaired_count': 1,
              'avg_repair_latency_ms': 2.0,
              'violations': [],
              'repair_notes': [],
              'elapsed_ms': 4.0,
            },
            'status': 'REPAIRED',
            'repaired_html': '<html>repaired</html>',
          },
          headers: {'x-storefront-version': 'version-repaired'},
        );
      }),
    );

    expect(result.report['passed'], isTrue);
    expect(result.repairedPage?.version, 'version-repaired');
    expect(result.repairedPage?.html, '<html>repaired</html>');
  });

  test('malformed QA report is rejected as an upstream contract failure', () async {
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.runQa('version-1', 'req-qa'),
        () => MockClient((_) async => jsonResponse({'qa_report': []})),
      ),
      throwsA(backendError(502, 'INVALID_RESPONSE')),
    );
  });

  test('malformed QA violation entries are rejected', () async {
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.runQa('version-1', 'req-qa'),
        () => MockClient(
          (_) async => jsonResponse({
            'qa_report': {
              'passed': false,
              'pass_rule': 'no-critical',
              'total_violations': 1,
              'critical_violations': 1,
              'repaired_count': 0,
              'avg_repair_latency_ms': null,
              'violations': [
                {'severity': 'critical'},
              ],
              'repair_notes': [],
              'elapsed_ms': 3.0,
            },
            'status': 'FAILED',
            'repaired_html': null,
          }),
        ),
      ),
      throwsA(backendError(502, 'INVALID_RESPONSE')),
    );
  });

  test('simulator ASR response is never accepted as live transcript', () async {
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.transcribe(
          Uint8List.fromList([1, 2, 3]),
          'en',
          'req-asr',
        ),
        () => MockClient((_) async => jsonResponse({
          'transcript': 'synthetic',
          'language': 'en',
          'confidence': 0.0,
          'segments': [],
          'mode': 'simulator',
          'warning': 'synthetic response',
        })),
      ),
      throwsA(backendError(503, 'ASR_SIMULATOR_MODE')),
    );
  });

  test('publish preserves failed QA gate error envelope', () async {
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.publish(
          'version-1',
          'req-publish',
          apiKey: 'operator-key',
        ),
        () => MockClient((request) async {
          expect(request.url.path, '/v1/publish');
          expect(request.headers['x-api-key'], 'operator-key');
          return jsonResponse({
            'error_code': 'PUBLISH_QA_NOT_PASSED',
            'message': 'This storefront version did not pass QA.',
          }, status: 409);
        }),
      ),
      throwsA(
        backendError(409, 'PUBLISH_QA_NOT_PASSED').having(
          (error) => error.message,
          'message',
          'This storefront version did not pass QA.',
        ),
      ),
    );
  });

  test('publish preserves unavailable QA upstream error', () async {
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.publish('version-1', 'req-publish'),
        () => MockClient((_) async => jsonResponse({
          'error_code': 'PUBLISH_QA_UNAVAILABLE',
          'message': 'A valid QA result could not be obtained.',
        }, status: 502)),
      ),
      throwsA(backendError(502, 'PUBLISH_QA_UNAVAILABLE')),
    );
  });

  test('publish preserves unauthorized API key error', () async {
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.publish('version-1', 'req-publish'),
        () => MockClient((_) async => jsonResponse({
          'error_code': 'UNAUTHORIZED',
          'message': 'missing or invalid API key',
        }, status: 401)),
      ),
      throwsA(backendError(401, 'UNAUTHORIZED')),
    );
  });

  test('non-JSON error responses still expose the HTTP status', () async {
    await expectLater(
      http.runWithClient(
        () => VoiceFrontBackendService.publish('version-1', 'req-publish'),
        () => MockClient((_) async => http.Response('gateway down', 503)),
      ),
      throwsA(
        isA<BackendException>().having(
          (error) => error.statusCode,
          'statusCode',
          503,
        ),
      ),
    );
  });

  test('transcribe uploads the WAV recording with the ASR contract', () async {
    late http.Request captured;
    final wav = wavFixture();
    final transcript = await http.runWithClient(
      () => VoiceFrontBackendService.transcribe(wav, 'en', 'req-wav'),
      () => MockClient((request) async {
        captured = request;
        return jsonResponse({
          'transcript': 'Tea shop',
          'language': 'en',
          'confidence': 0.9,
          'segments': [],
          'mode': 'live',
        });
      }),
    );

    expect(transcript, 'Tea shop');
    expect(captured.method, 'POST');
    expect(captured.url.path, '/v1/asr/transcribe');
    expect(captured.headers['x-request-id'], 'req-wav');
    expect(
      captured.headers['content-type'],
      startsWith('multipart/form-data; boundary='),
    );
    final multipart = latin1.decode(captured.bodyBytes);
    expect(multipart, contains('name="language"\r\n\r\nen'));
    expect(multipart, contains('name="audio_file"; filename="recording.wav"'));
    expect(multipart, contains('content-type: audio/wav'));
    expect(captured.bodyBytes, containsAllInOrder(wav));
  });
}

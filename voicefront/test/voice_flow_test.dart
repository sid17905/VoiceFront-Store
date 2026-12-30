import 'dart:convert';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:voicefront/screens/chat_screen.dart';

const recorderChannel = MethodChannel('voicefront/recorder');
const pathProviderChannel = MethodChannel('plugins.flutter.io/path_provider');

Future<void> withPlatform(
  TargetPlatform platform,
  Future<void> Function() body,
) async {
  debugDefaultTargetPlatformOverride = platform;
  try {
    await body();
  } finally {
    debugDefaultTargetPlatformOverride = null;
  }
}

void mockRecorder(Future<Object?> Function(MethodCall) handler) {
  final messenger = TestDefaultBinaryMessengerBinding
      .instance
      .defaultBinaryMessenger;
  messenger.setMockMethodCallHandler(recorderChannel, handler);
  addTearDown(() => messenger.setMockMethodCallHandler(recorderChannel, null));
}

void mockStorageChannel() {
  final messenger = TestDefaultBinaryMessengerBinding
      .instance
      .defaultBinaryMessenger;
  messenger.setMockMethodCallHandler(pathProviderChannel, (call) async {
    if (call.method == 'getApplicationDocumentsDirectory') {
      return Directory.systemTemp.path;
    }
    return null;
  });
  addTearDown(
    () => messenger.setMockMethodCallHandler(pathProviderChannel, null),
  );
}

Future<void> pumpChat(WidgetTester tester) async {
  await tester.pumpWidget(
    MaterialApp(
      home: ChatScreen(locale: 'en', onLocaleChanged: (_) {}),
    ),
  );
  await tester.runAsync(
    () => Future<void>.delayed(const Duration(milliseconds: 50)),
  );
  await tester.pumpAndSettle();
}

void main() {
  testWidgets('unsupported platforms explain the limitation without recording', (
    tester,
  ) async {
    await withPlatform(TargetPlatform.windows, () async {
      mockStorageChannel();
      var channelCalls = 0;
      mockRecorder((call) async {
        channelCalls += 1;
        return null;
      });

      await pumpChat(tester);
      await tester.tap(find.byTooltip('Record audio'));
      await tester.pump();

      expect(channelCalls, 0);
      expect(
        find.text(
          'Voice recording is available only in the Android app. Type your request instead.',
        ),
        findsOneWidget,
      );
    });
  });

  testWidgets('Android permission denial explains how to recover', (
    tester,
  ) async {
    await withPlatform(TargetPlatform.android, () async {
      mockStorageChannel();
      mockRecorder((call) async {
        if (call.method == 'start') {
          throw PlatformException(code: 'permission_denied');
        }
        return null;
      });

      await pumpChat(tester);
      await tester.tap(find.byTooltip('Record audio'));
      await tester.pumpAndSettle();

      expect(
        find.text(
          'Microphone access was denied. Allow it in device settings or type instead.',
        ),
        findsOneWidget,
      );
    });
  });

  testWidgets('Android ASR 503 shows an actionable unavailable notice', (
    tester,
  ) async {
    await withPlatform(TargetPlatform.android, () async {
      mockStorageChannel();
      mockRecorder((call) async {
        if (call.method == 'stop') return Uint8List(46);
        return null;
      });

      await http.runWithClient(
        () async {
          await pumpChat(tester);
          await tester.tap(find.byTooltip('Record audio'));
          await tester.pumpAndSettle();
          await tester.tap(find.byTooltip('Stop recording'));
          await tester.pumpAndSettle();
        },
        () => MockClient(
          (_) async => http.Response(
            jsonEncode({
              'transcript': 'synthetic',
              'language': 'en',
              'confidence': 0.0,
              'segments': [],
              'mode': 'simulator',
              'warning': 'synthetic response',
            }),
            200,
            headers: {'content-type': 'application/json; charset=utf-8'},
          ),
        ),
      );

      expect(
        find.text('Live transcription is unavailable. Type your request instead.'),
        findsOneWidget,
      );
    });
  });
}

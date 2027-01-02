import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:voicefront/main.dart';
import 'package:voicefront/screens/chat_screen.dart';
import 'package:voicefront/screens/webview_screen.dart';
import 'package:voicefront/services/account_manager.dart';
import 'package:voicefront/services/copy.dart';
import 'package:voicefront/services/voicefront_backend_service.dart';
import 'package:voicefront/theme/app_theme.dart';

class _Workspace extends DraftStore {
  _Workspace([this.data = const {}]);
  Map<String, dynamic> data;
  bool failWrites = false;

  @override
  Future<Map<String, dynamic>> load() async => data;

  @override
  Future<void> save(Map<String, dynamic> data) async {
    if (failWrites) throw const FileSystemException('write failed');
    this.data = jsonDecode(jsonEncode(data)) as Map<String, dynamic>;
  }
}

Future<void> _openChat(
  WidgetTester tester,
  DraftStore storage, {
  String locale = 'en',
}) async {
  await tester.pumpWidget(
    MaterialApp(
      locale: Locale(locale),
      supportedLocales: languages.keys.map((code) => Locale(code)),
      localizationsDelegates: GlobalMaterialLocalizations.delegates,
      theme: AppTheme.lightTheme(),
      darkTheme: AppTheme.darkTheme(),
      home: ChatScreen(
        locale: locale,
        onLocaleChanged: (_) {},
        storage: storage,
      ),
    ),
  );
  await tester.pumpAndSettle();
}

Future<void> _tap(WidgetTester tester, String text) async {
  await tester.tap(find.text(text).last);
  await tester.pumpAndSettle();
}

Finder _field(String key) => find.byKey(ValueKey(key));

http.Response _json(Object data, {String? version, int status = 200}) =>
    http.Response.bytes(
      utf8.encode(jsonEncode(data)),
      status,
      // MockClient passes headers through. Real http clients lowercase them.
      headers: {'x-storefront-version': ?version},
    );

const _pass = {
  'passed': true,
  'pass_rule': 'no-critical',
  'total_violations': 0,
  'critical_violations': 0,
  'repaired_count': 0,
  'violations': [],
};

const _fail = {
  'passed': false,
  'pass_rule': 'no-critical',
  'total_violations': 1,
  'critical_violations': 1,
  'repaired_count': 0,
  'violations': [
    {'rule_id': 'contrast', 'severity': 'critical'},
  ],
};

Map<String, dynamic> _stored(String id, [Map<String, dynamic>? report]) => {
  'id': id,
  'html': '<main>$id</main>',
  'locale': 'en',
  'spec': {'shop_name': 'Tea shop', 'category': 'food'},
  'report': report,
};

FilledButton _publishFor(WidgetTester tester, String id) =>
    tester.widget<FilledButton>(
      find.descendant(
        of: find.byKey(ValueKey(id)),
        matching: find.widgetWithText(FilledButton, 'Publish'),
      ),
    );

void main() {
  group('Client accessibility', _accessibilityTests);
  testWidgets('app renders the chat shell', (WidgetTester tester) async {
    await tester.pumpWidget(const VoiceFrontApp());
    await tester.pump();

    expect(find.byType(MaterialApp), findsOneWidget);
    expect(find.textContaining('VoiceFront'), findsWidgets);
  });

  group('Draft editor', _draftTests);
  group('Recorder', _recorderTests);
  group('Storefront versions', _versionTests);
  group('Client requests', _requestTests);
}

Future<void> _accessibilityChecks(WidgetTester tester) async {
  await expectLater(tester, meetsGuideline(labeledTapTargetGuideline));
  await expectLater(tester, meetsGuideline(androidTapTargetGuideline));
  await expectLater(tester, meetsGuideline(textContrastGuideline));
}

void _largeTextPhone(WidgetTester tester) {
  tester.view
    ..devicePixelRatio = 1
    ..physicalSize = const Size(320, 568);
  tester.platformDispatcher.textScaleFactorTestValue = 2;
  addTearDown(tester.view.reset);
  addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
}

void _expectNotice(WidgetTester tester, String text) {
  expect(find.text(text), findsOneWidget);
  expect(
    tester.getSemantics(find.text(text)),
    isSemantics(label: text, isLiveRegion: true),
  );
}

void _recorderTests() {
  const channel = MethodChannel('voicefront/recorder');
  final android = TargetPlatformVariant.only(TargetPlatform.android);
  final start = find.byTooltip('Record audio');
  final stop = find.byTooltip('Stop recording');
  final field = find.byType(TextField);

  void recorder(
    WidgetTester tester,
    Future<Object?> Function(MethodCall) handler,
  ) {
    final messenger = tester.binding.defaultBinaryMessenger;
    messenger.setMockMethodCallHandler(channel, handler);
    addTearDown(() => messenger.setMockMethodCallHandler(channel, null));
  }

  testWidgets('non-Android targets keep text entry without calling the mic', (
    tester,
  ) async {
    var calls = 0;
    recorder(tester, (_) async {
      calls++;
      return null;
    });
    await _openChat(tester, _Workspace());
    await tester.enterText(field, 'Tea shop');
    await tester.tap(start);
    await tester.pumpAndSettle();
    _expectNotice(
      tester,
      const VoiceFrontCopy('en').text('recordingUnsupported'),
    );
    expect(calls, 0);
    expect(find.text('Tea shop'), findsOneWidget);
    expect(tester.widget<TextField>(field).enabled, isTrue);
  }, variant: TargetPlatformVariant.all(excluding: {TargetPlatform.android}));

  for (final pending in [false, true]) {
    testWidgets('backgrounding discards audio (permission pending: $pending)', (
      tester,
    ) async {
      final permission = Completer<void>();
      final calls = <String>[];
      var uploads = 0;
      recorder(tester, (call) async {
        calls.add(call.method);
        if (call.method == 'stop') return Uint8List(46);
        if (pending) await permission.future;
        return null;
      });
      await http.runWithClient(
        () async {
          await _openChat(tester, _Workspace());
          await tester.enterText(field, 'Tea shop');
          await tester.tap(start);
          await tester.pump();
          tester.binding.handleAppLifecycleStateChanged(
            AppLifecycleState.inactive,
          );
          await tester.pump();
          expect(calls, ['start']);
          tester.binding.handleAppLifecycleStateChanged(
            AppLifecycleState.hidden,
          );
          tester.binding.handleAppLifecycleStateChanged(
            AppLifecycleState.paused,
          );
          tester.binding.handleAppLifecycleStateChanged(
            AppLifecycleState.hidden,
          );
          tester.binding.handleAppLifecycleStateChanged(
            AppLifecycleState.inactive,
          );
          tester.binding.handleAppLifecycleStateChanged(
            AppLifecycleState.resumed,
          );
          permission.complete();
          await tester.pumpAndSettle();
          expect(stop, findsNothing);
          expect(tester.widget<TextField>(field).enabled, isTrue);
          expect(find.text('Tea shop'), findsOneWidget);
          _expectNotice(
            tester,
            'Recording interrupted. Try again or type instead.',
          );
          await tester.pump(const Duration(seconds: 31));
        },
        () => MockClient((_) async {
          uploads++;
          return _json({}, status: 503);
        }),
      );
      expect(calls, ['start', 'stop']);
      expect(uploads, 0);
    }, variant: android);
  }

  testWidgets('auto-stop appends one transcript and waits for review', (
    tester,
  ) async {
    final calls = <String>[];
    final requests = <String>[];
    recorder(tester, (call) async {
      calls.add(call.method);
      return call.method == 'stop' ? Uint8List(46) : null;
    });
    await http.runWithClient(
      () async {
        await _openChat(tester, _Workspace());
        await tester.enterText(field, 'Tea shop');
        await tester.tap(start);
        await tester.pumpAndSettle();
        tester.binding.handleAppLifecycleStateChanged(
          AppLifecycleState.inactive,
        );
        tester.binding.handleAppLifecycleStateChanged(
          AppLifecycleState.resumed,
        );
        await tester.pump(const Duration(seconds: 29));
        expect(stop, findsOneWidget);
        await tester.pump(const Duration(seconds: 1));
        await tester.pumpAndSettle();
      },
      () => MockClient((request) async {
        requests.add(request.url.path);
        return _json({'mode': 'live', 'transcript': ' in Pune '});
      }),
    );
    expect(calls, ['start', 'stop']);
    expect(requests, ['/v1/asr/transcribe']);
    expect(find.text('Tea shop in Pune'), findsOneWidget);
    _expectNotice(tester, 'Review the transcript before sending.');
    expect(tester.widget<TextField>(field).enabled, isTrue);
  }, variant: android);

  testWidgets(
    'a transcript that exceeds the limit keeps the typed brief intact',
    (tester) async {
      recorder(
        tester,
        (call) async => call.method == 'stop' ? Uint8List(46) : null,
      );
      final brief = 'a' * 3999;
      await http.runWithClient(
        () async {
          await _openChat(tester, _Workspace());
          await tester.enterText(field, brief);
          await tester.tap(start);
          await tester.pumpAndSettle();
          await tester.tap(stop);
          await tester.pumpAndSettle();
        },
        () => MockClient(
          (_) async => _json({'mode': 'live', 'transcript': 'tea'}),
        ),
      );
      _expectNotice(tester, const VoiceFrontCopy('en').text('tooLarge'));
      expect(tester.widget<TextField>(field).controller!.text, brief);
    },
    variant: android,
  );

  testWidgets(
    'empty recording and ASR outage leave the brief editable for retry',
    (tester) async {
      var stops = 0;
      var uploads = 0;
      recorder(tester, (call) async {
        if (call.method == 'start') return null;
        return Uint8List(++stops == 1 ? 44 : 46);
      });
      await http.runWithClient(
        () async {
          await _openChat(tester, _Workspace());
          await tester.enterText(field, 'Tea shop');
          for (final label in [
            'recordingEmpty',
            'asrUnavailable',
            'transcript',
          ]) {
            await tester.tap(start);
            await tester.pumpAndSettle();
            await tester.tap(stop);
            await tester.pumpAndSettle();
            _expectNotice(tester, const VoiceFrontCopy('en').text(label));
            expect(tester.widget<TextField>(field).enabled, isTrue);
            expect(
              find.text(
                label == 'transcript' ? 'Tea shop open daily' : 'Tea shop',
              ),
              findsOneWidget,
            );
          }
        },
        () => MockClient((_) async {
          if (++uploads == 1) return _json({}, status: 503);
          return _json({'mode': 'live', 'transcript': 'open daily'});
        }),
      );
      expect(uploads, 2);
    },
    variant: android,
  );
}

void _accessibilityTests() {
  for (final brightness in Brightness.values) {
    testWidgets(
      'labels, tap sizes and text contrast in ${brightness.name} mode',
      (tester) async {
        tester.platformDispatcher.platformBrightnessTestValue = brightness;
        addTearDown(tester.platformDispatcher.clearPlatformBrightnessTestValue);
        await _openChat(
          tester,
          _Workspace({
            'draft': {
              'shop_name': '',
              'category': 'food',
              'products': [
                {'name': 'Tea'},
              ],
            },
            'versions': [_stored('preview', _pass)],
          }),
        );
        expect(
          Theme.of(tester.element(find.byType(ChatScreen))).brightness,
          brightness,
        );
        await _accessibilityChecks(tester);
        await _tap(tester, 'Review shop details');
        await _tap(tester, 'Generate preview');
        _expectNotice(tester, 'Enter a shop name.');
        await _accessibilityChecks(tester);
      },
      variant: TargetPlatformVariant({
        TargetPlatform.android,
        TargetPlatform.windows,
      }),
    );
  }

  testWidgets('Tab follows the toolbar and composer in both directions', (
    tester,
  ) async {
    await _openChat(tester, _Workspace());
    final input = find.byType(EditableText);
    for (final control in [
      find.byTooltip('Open navigation menu'),
      find.byTooltip('App and speech language'),
      find.byTooltip('New draft'),
      find.byTooltip('Record audio'),
      input,
      find.byTooltip('Create draft'),
    ]) {
      await tester.sendKeyEvent(LogicalKeyboardKey.tab);
      await tester.pumpAndSettle();
      expect(tester.getSemantics(control), isSemantics(isFocused: true));
    }
    await tester.sendKeyDownEvent(LogicalKeyboardKey.shiftLeft);
    await tester.sendKeyEvent(LogicalKeyboardKey.tab);
    await tester.sendKeyUpEvent(LogicalKeyboardKey.shiftLeft);
    await tester.pumpAndSettle();
    expect(tester.getSemantics(input), isSemantics(isFocused: true));
  });

  testWidgets('Tab reaches draft fields and each product has distinct labels', (
    tester,
  ) async {
    await tester.binding.setSurfaceSize(const Size(720, 1000));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    await _openChat(
      tester,
      _Workspace({
        'draft': {
          'shop_name': 'Cafe',
          'category': 'food',
          'products': [
            {'name': 'Tea'},
            {'name': 'Cake'},
          ],
        },
      }),
    );
    await _tap(tester, 'Review shop details');
    await tester.tap(_field('shop_name'));
    final menus = find.byType(DropdownButtonFormField<String>);
    for (final control in [
      _field('description'),
      menus.first,
      menus.last,
      _field('product').first,
      find.byIcon(Icons.remove_circle_outline).first,
      _field('price').first,
      _field('currency').first,
      _field('product').last,
    ]) {
      await tester.sendKeyEvent(LogicalKeyboardKey.tab);
      await tester.pumpAndSettle();
      expect(tester.getSemantics(control), isSemantics(isFocused: true));
    }
    for (final field in ['Item name', 'Remove', 'Price', 'Currency']) {
      for (final index in [1, 2]) {
        expect(find.bySemanticsLabel('Item $index · $field'), findsOneWidget);
      }
    }
    await tester.tap(find.byTooltip('Remove').first);
    await tester.pumpAndSettle();
    expect(
      tester.getSemantics(_field('product')),
      isSemantics(label: 'Item 1 · Item name', value: 'Cake'),
    );
  });

  for (final locale in languages.keys) {
    final copy = VoiceFrontCopy(locale);
    testWidgets('empty chat and request errors at 200% in $locale', (
      tester,
    ) async {
      _largeTextPhone(tester);
      await http.runWithClient(
        () async {
          await _openChat(
            tester,
            _Workspace({
              'issues': [null],
            }),
            locale: locale,
          );
          expect(
            find.text(copy.text('describe')).hitTestable(),
            findsOneWidget,
          );
          final field = find.byType(EditableText);
          await tester.enterText(field, 'Tea\nCoffee\nMilk\nCake');
          tester.view.viewInsets = const FakeViewPadding(bottom: 240);
          await tester.pumpAndSettle();
          expect(
            tester.getSemantics(field),
            isSemantics(
              isTextField: true,
              label: copy.text('description'),
              value: 'Tea\nCoffee\nMilk\nCake',
            ),
          );
          final send = find.byTooltip(copy.text('send'));
          await tester.tap(send);
          await tester.pumpAndSettle();
          _expectNotice(tester, copy.text('rateLimit'));
          expect(find.textContaining('internal detail'), findsNothing);
          expect(send.hitTestable(), findsOneWidget);
          expect(tester.getBottomRight(send).dy, lessThanOrEqualTo(568 - 240));
          await tester.ensureVisible(find.text(copy.text('storage')));
          await tester.pumpAndSettle();
          _expectNotice(tester, copy.text('storage'));
        },
        () => MockClient(
          (_) async => _json({'message': 'internal detail'}, status: 429),
        ),
      );
    });

    testWidgets(
      'draft validation and stacked price fields at 200% in $locale',
      (tester) async {
        _largeTextPhone(tester);
        final storage = _Workspace({
          'draft': {
            'shop_name': '',
            'category': 'electronics',
            'products': [
              {'name': 'Tea'},
            ],
          },
        });
        await _openChat(tester, storage, locale: locale);
        await _tap(tester, copy.text('review'));
        await tester.ensureVisible(find.text(copy.text('generate')));
        await _tap(tester, copy.text('generate'));
        _expectNotice(tester, copy.text('nameRequired'));
        await tester.enterText(_field('shop_name'), 'Tea');
        await tester.pumpAndSettle();
        expect(find.text(copy.text('nameRequired')), findsNothing);
        await tester.scrollUntilVisible(
          _field('price'),
          160,
          scrollable: find.byType(Scrollable).first,
        );
        await tester.pumpAndSettle();
        expect(
          tester.getBottomLeft(_field('price')).dy,
          lessThanOrEqualTo(tester.getTopLeft(_field('currency')).dy),
        );
        expect(
          tester.getSemantics(_field('price')),
          isSemantics(label: '${copy.text('item')} 1 · ${copy.text('price')}'),
        );
        tester.view.viewInsets = const FakeViewPadding(bottom: 240);
        await tester.enterText(_field('price'), '25');
        await tester.pumpAndSettle();
        await tester.ensureVisible(find.text(copy.text('save')));
        await _tap(tester, copy.text('save'));
        expect(storage.data['draft']['products'].single['price'], 25);
      },
    );

    testWidgets('preview fallback is announced at 200% in $locale', (
      tester,
    ) async {
      _largeTextPhone(tester);
      await tester.pumpWidget(
        MaterialApp(
          home: StorefrontPreviewScreen(
            version: StorefrontVersion.fromJson(_stored('v1')),
            copy: copy,
          ),
        ),
      );
      await tester.pumpAndSettle();
      _expectNotice(tester, copy.text('previewUnavailable'));
      expect(find.text(copy.text('publish')), findsNothing);
    });
  }

  testWidgets('preview mode exposes its selection and changes the page width', (
    tester,
  ) async {
    _largeTextPhone(tester);
    const page = SizedBox(key: ValueKey('page'));
    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.lightTheme(),
        home: Scaffold(
          body: PreviewViewport(
            copy: const VoiceFrontCopy('mr'),
            footer: const SelectionArea(
              child: Text('https://example.org/storefronts/version/index.html'),
            ),
            child: page,
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();
    final mobile = find.text('मोबाईल');
    final desktop = find.text('डेस्कटॉप');
    expect(tester.getSemantics(mobile), isSemantics(isSelected: true));
    expect(tester.getSize(find.byWidget(page)).width, 320);
    await tester.tap(desktop);
    await tester.pumpAndSettle();
    expect(tester.getSemantics(desktop), isSemantics(isSelected: true));
    expect(tester.getSemantics(mobile), isSemantics(isSelected: false));
    expect(tester.getSize(find.byWidget(page)).width, 1024);
    expect(tester.getSize(find.byWidget(page)).height, greaterThan(0));
  });
}

void _draftTests() {
  testWidgets(
    'draft recovery keeps unrelated warnings through restart and a failed render',
    (tester) async {
      await tester.binding.setSurfaceSize(const Size(720, 1500));
      addTearDown(() => tester.binding.setSurfaceSize(null));
      final storage = _Workspace({
        'draft': {
          'shop_name': '',
          'category': 'electronics',
          'products': [
            {'name': 'Duplicate'},
            {'name': 'Laptop', 'price': 54},
          ],
        },
        'issues': [
          'shop_name',
          'products.0.name',
          'products[1].price',
          'contact.phone',
        ],
        'versions': [
          StorefrontVersion.fromJson({
            ..._stored('old', _pass),
            'url': 'https://example.org/storefronts/old/index.html',
          }).toJson(),
        ],
      });
      final original = jsonEncode(storage.data['versions']);
      await _openChat(tester, storage);
      await _tap(tester, 'Review shop details');
      await tester.tap(find.byTooltip('Remove').first);
      await tester.pumpAndSettle();
      expect(find.textContaining('Item 1 · Price'), findsOneWidget);
      await _tap(tester, 'Save draft');
      expect(storage.data['issues'], [
        'shop_name',
        'products.0.price',
        'contact.phone',
      ]);

      await tester.pumpWidget(const SizedBox.shrink());
      await _openChat(tester, storage);
      await _tap(tester, 'Review shop details');
      expect(find.textContaining('Item 1 · Price'), findsOneWidget);
      await tester.enterText(_field('shop_name'), 'Rahul Electronics');
      await _tap(tester, 'Save draft');
      expect(storage.data['issues'], ['products.0.price', 'contact.phone']);
      final failedRequests = <String>[];
      await http.runWithClient(
        () async {
          await _tap(tester, 'Review shop details');
          await _tap(tester, 'Generate preview');
        },
        () => MockClient((request) async {
          failedRequests.add(request.url.path);
          return _json({}, status: 503);
        }),
      );
      expect(failedRequests, ['/v1/layout/generate']);
      expect(storage.data['issues'], ['products.0.price', 'contact.phone']);
      expect(jsonEncode(storage.data['versions']), original);

      await tester.pumpWidget(const SizedBox.shrink());
      await _openChat(tester, storage);
      final ports = <int>[];
      await http.runWithClient(
        () async {
          await _tap(tester, 'Review shop details');
          expect(find.textContaining('Item 1 · Price'), findsOneWidget);
          await tester.enterText(_field('price'), '५४,९९०');
          await _tap(tester, 'Generate preview');
        },
        () => MockClient((request) async {
          ports.add(request.url.port);
          if (request.url.port == 8004) {
            return _json({'status': 'PASSED', 'qa_report': _pass});
          }
          return _json({'html': '<main>Laptop</main>'}, version: 'fixed');
        }),
      );
      expect(ports, [8003, 8004]);
      expect(storage.data['issues'], ['contact.phone']);
      expect(storage.data['draft']['products'].single['price'], 54990);
      final versions = storage.data['versions'] as List;
      expect(versions.first['spec'], storage.data['draft']);
      expect(versions.first['id'], 'fixed');
      expect(versions.first['report'], _pass);
      expect(jsonEncode(versions.skip(1).toList()), original);
    },
  );

  testWidgets(
    'draft recovery parses grouped amounts and preserves text prices',
    (tester) async {
      await tester.binding.setSurfaceSize(const Size(720, 1550));
      addTearDown(() => tester.binding.setSurfaceSize(null));
      final storage = _Workspace({
        'draft': {
          'shop_name': 'Shop',
          'category': 'electronics',
          'products': [
            for (var i = 0; i < 4; i++) {'name': 'Item $i'},
          ],
        },
      });
      await _openChat(tester, storage);
      await _tap(tester, 'Review shop details');
      for (final (index, value) in [
        '3,499',
        '१,२३,४५६.५०',
        '10,50',
        'Market rate',
      ].indexed) {
        await tester.enterText(_field('price').at(index), value);
      }
      await _tap(tester, 'Save draft');
      final products = storage.data['draft']['products'] as List;
      expect(products.map((p) => p['price']), [
        3499,
        123456.5,
        '10,50',
        'Market rate',
      ]);
    },
  );

  for (final locale in languages.keys) {
    testWidgets('review issues and generate a corrected $locale page', (
      tester,
    ) async {
      final copy = VoiceFrontCopy(locale);
      final storage = _Workspace();
      final requests = <http.Request>[];
      await http.runWithClient(
        () async {
          await _openChat(tester, storage, locale: locale);
          await tester.enterText(find.byType(TextField), 'Tea for 20');
          await tester.tap(find.byTooltip(copy.text('send')));
          await tester.pumpAndSettle();
          await _tap(tester, copy.text('review'));
          final issues = tester
              .widget<Text>(find.textContaining(copy.text('issues')))
              .data!;
          expect(
            issues,
            contains('${copy.text('item')} 1 · ${copy.text('price')}'),
          );
          expect(issues, contains(copy.text('phone')));
          expect(issues, contains(copy.text('city')));
          expect(issues, isNot(contains('internal reason')));
          await _tap(tester, copy.text('generate'));
          expect(find.text(copy.text('nameRequired')), findsOneWidget);
          expect(requests, hasLength(1));
          await tester.enterText(_field('shop_name'), 'चहा');
          await _tap(tester, copy.text('generate'));
        },
        () => MockClient((request) async {
          requests.add(request);
          return switch (request.url.port) {
            8002 => _json({
              'storefront_spec': {
                'shop_name': 'Storefront',
                'source': 'fallback',
                'category': 'food',
                'products': [
                  {'name': 'Tea'},
                ],
              },
              'is_valid': false,
              'invalid_fields': [
                for (final field in [
                  'shop_name',
                  'products.0.price',
                  'contact.phone',
                  'location.city',
                ])
                  {'field': field, 'reason': 'internal reason'},
              ],
            }),
            8003 => _json({'html': '<main>चहा</main>'}, version: 'version-new'),
            8004 => _json({'status': 'PASSED', 'qa_report': _pass}),
            _ => throw StateError('Unexpected request'),
          };
        }),
      );
      expect(requests.map((r) => r.url.port), [8002, 8003, 8004]);
      expect(requests[1].headers['accept-language'], locale);
      expect(
        jsonDecode(utf8.decode(requests[1].bodyBytes))['shop_name'],
        'चहा',
      );
      expect(storage.data['versions'].single['locale'], locale);
      expect(storage.data['versions'].single['report'], _pass);
    });
  }

  testWidgets('edit a copy of a version and choose a separate page language', (
    tester,
  ) async {
    await tester.binding.setSurfaceSize(const Size(700, 1600));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    final original = StorefrontVersion(
      id: 'version-original',
      html: '<main>Tea</main>',
      locale: 'en',
      spec: {
        'shop_name': 'Tea shop',
        'category': 'food',
        'products': [
          {'name': 'Tea', 'price': 5, 'description': 'Leaf'},
        ],
        'location': {'city': 'Mumbai', 'lat': 19.1},
        'contact': {'phone': '123'},
      },
    );
    final before = jsonEncode(original.toJson());
    final storage = _Workspace({
      'versions': [original.toJson()],
    });
    await _openChat(tester, storage);
    await _tap(tester, 'Edit');
    final menus = find.byType(DropdownButtonFormField<String>);
    await tester.tap(menus.first);
    await tester.pumpAndSettle();
    await _tap(tester, 'Services');
    await tester.tap(menus.last);
    await tester.pumpAndSettle();
    await _tap(tester, 'मराठी');
    for (final entry in {
      'shop_name': 'Tea tours',
      'description': 'Tasting',
      'product': 'Tour',
      'price': '१२.५०',
      'currency': 'inr',
      'hours': 'Mon 9–5\nTue 10–6',
      'location': 'Station Road',
      'city': 'Pune',
      'phone': '456',
      'email': 'shop@example.org',
    }.entries) {
      await tester.enterText(_field(entry.key), entry.value);
    }
    await _tap(tester, 'Add item');
    await tester.enterText(_field('product').last, 'Sample');
    await tester.tap(find.byTooltip('Remove').last);
    await tester.pumpAndSettle();
    await _tap(tester, 'Save draft');
    expect(storage.data['pageLanguage'], 'mr');
    expect(storage.data['draft'], {
      'shop_name': 'Tea tours',
      'description': 'Tasting',
      'category': 'services',
      'products': [
        {
          'name': 'Tour',
          'price': 12.5,
          'currency': 'INR',
          'description': 'Leaf',
        },
      ],
      'hours': ['Mon 9–5', 'Tue 10–6'],
      'location': {'address': 'Station Road', 'city': 'Pune', 'lat': 19.1},
      'contact': {'phone': '456', 'email': 'shop@example.org'},
    });
    expect(jsonEncode(storage.data['versions'].single), before);
    expect(jsonEncode(original.toJson()), before);
    late http.Request layout;
    await http.runWithClient(
      () async {
        await _tap(tester, 'Review shop details');
        await _tap(tester, 'Generate preview');
      },
      () => MockClient((request) async {
        if (request.url.port == 8004) {
          return _json({'status': 'PASSED', 'qa_report': _pass});
        }
        layout = request;
        return _json({'html': '<main>Tour</main>'}, version: 'version-tour');
      }),
    );
    expect(layout.headers['accept-language'], 'mr');
    expect(jsonDecode(utf8.decode(layout.bodyBytes)), storage.data['draft']);
    expect(storage.data['versions'].first['id'], 'version-tour');
  });

  testWidgets(
    'off-screen fields block generation but an incomplete catalog can be saved',
    (tester) async {
      final storage = _Workspace({
        'issues': ['products.0.price'],
        'draft': {
          'shop_name': '  ',
          'products': [
            {'name': '', 'price': 45},
            for (var i = 1; i < 60; ++i) {'name': 'Tea $i'},
          ],
        },
      });
      await _openChat(tester, storage);
      await _tap(tester, 'Review shop details');
      await tester.scrollUntilVisible(
        _field('instagram'),
        500,
        scrollable: find.byType(Scrollable).first,
      );
      await tester.pumpAndSettle();
      expect(_field('shop_name'), findsNothing);
      await _tap(tester, 'Generate preview');
      expect(find.text('Enter a shop name.'), findsOneWidget);
      await tester.scrollUntilVisible(
        _field('shop_name'),
        -500,
        scrollable: find.byType(Scrollable).first,
      );
      await tester.enterText(_field('shop_name'), 'Shop');
      await _tap(tester, 'Generate preview');
      expect(find.text('Choose a category.'), findsOneWidget);
      await tester.tap(find.byType(DropdownButtonFormField<String>).first);
      await tester.pumpAndSettle();
      await _tap(tester, 'Food');
      await _tap(tester, 'Generate preview');
      expect(
        find.text('Item 1 · Enter a name or remove this item.'),
        findsOneWidget,
      );
      await _tap(tester, 'Save draft');
      expect(storage.data['draft']['products'], hasLength(60));
      expect(storage.data['draft']['products'].first, {
        'name': '',
        'price': 45,
      });
      expect(storage.data['issues'], ['products.0.price']);
      expect(storage.data['versions'], isEmpty);
    },
  );
}

void _versionTests() {
  test(
    'draft recovery discards mismatched links without losing saved versions',
    () {
      const live = 'https://example.org/storefronts/first/index.html';
      for (final value in [
        live,
        'https://example.org/storefronts/other/index.html',
        'http://example.org/storefronts/first/index.html',
        '$live?extra=1',
        '$live#fragment',
        'https://example.org/',
        42,
      ]) {
        final restored = StorefrontVersion.fromJson({
          ..._stored('first', _pass),
          'url': value,
        });
        expect(restored.id, 'first');
        expect(restored.html, '<main>first</main>');
        expect(restored.passed, isTrue);
        expect(restored.url, value == live ? live : isNull);
        expect(restored.toJson()['url'], restored.url);
      }
    },
  );

  test('draft recovery reads a flushed first save and prefers the committed workspace', () async {
    final dir = await Directory.systemTemp.createTemp(
      'voicefront-interrupted-',
    );
    addTearDown(() => dir.delete(recursive: true));
    final pending = File('${dir.path}/voicefront-workspace.json.tmp');
    final first = {
      'issues': ['contact.phone'],
      'versions': [_stored('first')],
    };
    final store = DraftStore(directory: dir);
    await pending.writeAsString('{');
    await expectLater(store.load(), throwsFormatException);
    await pending.writeAsString(jsonEncode(first), flush: true);
    expect(await store.load(), first);
    await store.save(first);
    await pending.writeAsString('{"versions": []}');
    expect(await DraftStore(directory: dir).load(), first);
  });

  testWidgets(
    'audit and repair keep separate reports and publish only the passing ID',
    (tester) async {
      await tester.binding.setSurfaceSize(const Size(750, 1000));
      addTearDown(() => tester.binding.setSurfaceSize(null));
      final storage = _Workspace({
        'versions': [_stored('original')],
      });
      final requests = <Map<String, dynamic>>[];
      const live = 'https://example.org/storefronts/revision/index.html';
      await http.runWithClient(
        () async {
          await _openChat(tester, storage);
          expect(_publishFor(tester, 'original').onPressed, isNull);
          await _tap(tester, 'Run QA');
          expect(find.text('QA found critical issues'), findsOneWidget);
          expect(_publishFor(tester, 'original').onPressed, isNull);
          await _tap(tester, 'Try repairs');
          expect(_publishFor(tester, 'original').onPressed, isNull);
          expect(_publishFor(tester, 'revision').onPressed, isNotNull);
          await tester.tap(
            find.descendant(
              of: find.byKey(const ValueKey('revision')),
              matching: find.text('Publish'),
            ),
          );
          await tester.pumpAndSettle();
        },
        () => MockClient((request) async {
          final body = jsonDecode(request.body) as Map<String, dynamic>;
          requests.add(body);
          if (request.url.port == 8005) return _json({'live_url': live});
          if (body['auto_repair'] == true) {
            return _json({
              'status': 'REPAIRED',
              'qa_report': {..._pass, 'repaired_count': 1},
              'repaired_html': '<main>Repaired</main>',
            }, version: 'revision');
          }
          return _json({'status': 'FAILED', 'qa_report': _fail});
        }),
      );
      expect(requests, [
        {'version_id': 'original', 'auto_repair': false},
        {'version_id': 'original', 'auto_repair': true},
        {'version_id': 'revision'},
      ]);
      final versions = storage.data['versions'] as List;
      expect(versions, hasLength(2));
      expect(versions.last['report'], _fail);
      expect(versions.last['html'], '<main>original</main>');
      expect(versions.last['url'], isNull);
      expect(versions.first['html'], '<main>Repaired</main>');
      expect(versions.first['report']['repaired_count'], 1);
      expect(versions.first['url'], live);
      await tester.pumpWidget(const SizedBox.shrink());
      await _openChat(tester, storage);
      expect(_publishFor(tester, 'original').onPressed, isNull);
      expect(_publishFor(tester, 'revision').onPressed, isNotNull);
      expect(find.text(live), findsOneWidget);
      final link = find.descendant(
        of: find.byType(SelectionArea),
        matching: find.text(live),
      );
      expect(
        tester.getSemantics(link),
        isSemantics(label: live, isTextField: false),
      );
    },
  );

  for (final id in [null, 'existing', 'partial']) {
    testWidgets('repair cannot transfer a pass to the wrong version ($id)', (
      tester,
    ) async {
      final storage = _Workspace({
        'versions': [_stored('existing', _fail)],
      });
      final partial = id == 'partial';
      await http.runWithClient(
        () async {
          await _openChat(tester, storage);
          await _tap(tester, 'Try repairs');
        },
        () => MockClient(
          (_) async => _json({
            'status': partial ? 'FAILED' : 'REPAIRED',
            'qa_report': {...(partial ? _fail : _pass), 'repaired_count': 1},
            'repaired_html': '<main>Attempt</main>',
          }, version: id),
        ),
      );
      expect(_publishFor(tester, 'existing').onPressed, isNull);
      final versions = storage.data['versions'] as List;
      if (partial) {
        expect(versions, hasLength(2));
        expect(versions.first['id'], 'partial');
        expect(_publishFor(tester, 'partial').onPressed, isNull);
      } else {
        expect(versions, hasLength(1));
        expect(versions.single['report'], isNull);
        expect(find.text('Run QA'), findsOneWidget);
      }
    });
  }

  testWidgets('contradictory QA status cannot enable Publish', (tester) async {
    final storage = _Workspace({
      'versions': [_stored('pending')],
    });
    await http.runWithClient(
      () async {
        await _openChat(tester, storage);
        await _tap(tester, 'Run QA');
      },
      () => MockClient(
        (_) async => _json({'status': 'FAILED', 'qa_report': _pass}),
      ),
    );
    expect(_publishFor(tester, 'pending').onPressed, isNull);
    expect(find.text('QA unavailable'), findsOneWidget);
    expect(storage.data['versions'].single['report'], isNull);
  });

  testWidgets(
    'preview without a WebView shows a notice and returns to the chat',
    (tester) async {
      final storage = _Workspace({
        'versions': [_stored('preview', _fail)],
      });
      await _openChat(tester, storage);
      await _tap(tester, 'Preview');
      expect(find.textContaining('Preview is unavailable.'), findsOneWidget);
      expect(find.text('Publish'), findsNothing);
      await tester.pageBack();
      await tester.pumpAndSettle();
      expect(_publishFor(tester, 'preview').onPressed, isNull);
    },
  );

  test('a pass with noncritical findings publishes only while idle', () {
    final version = StorefrontVersion.fromJson(
      _stored('checked', {
        ..._pass,
        'total_violations': 1,
        'violations': [
          {'rule_id': 'heading-order', 'severity': 'minor'},
        ],
      }),
    );
    expect(version.canPublish, isTrue);
    version.auditing = true;
    expect(version.canPublish, isFalse);
    version.auditing = false;
    version.publishing = true;
    expect(version.canPublish, isFalse);
  });

  testWidgets('fresh publish QA rejection invalidates the cached pass', (
    tester,
  ) async {
    final storage = _Workspace({
      'versions': [_stored('v1', _pass)],
    });
    await http.runWithClient(
      () async {
        await _openChat(tester, storage);
        await _tap(tester, 'Publish');
      },
      () => MockClient(
        (_) async =>
            _json({'error_code': 'PUBLISH_QA_NOT_PASSED'}, status: 409),
      ),
    );
    expect(_publishFor(tester, 'v1').onPressed, isNull);
    expect(storage.data['versions'].single['report'], isNull);
    expect(storage.data['versions'].single['auditFailed'], isTrue);
    expect(find.text('Run QA'), findsOneWidget);
  });

  testWidgets('a missing bundle allows immediate preview regeneration', (
    tester,
  ) async {
    await tester.binding.setSurfaceSize(const Size(720, 1100));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    final draft = {
      'shop_name': 'Sun Cafe',
      'category': 'food',
      'products': [
        {'name': 'Tea', 'price': 99.5},
      ],
    };
    final storage = _Workspace({
      'draft': draft,
      'issues': ['contact.phone'],
      'versions': [
        {..._stored('v1', _pass), 'spec': draft},
      ],
    });
    final requests = <http.Request>[];
    await http.runWithClient(
      () async {
        await _openChat(tester, storage);
        await _tap(tester, 'Publish');
        expect(
          find.textContaining('This version is unavailable.'),
          findsOneWidget,
        );
        expect(_publishFor(tester, 'v1').onPressed, isNull);
        await _tap(tester, 'Review shop details');
        expect(find.text('Generate preview').hitTestable(), findsOneWidget);
        await _tap(tester, 'Generate preview');
      },
      () => MockClient((request) async {
        requests.add(request);
        return switch (request.url.port) {
          8005 => _json({
            'error_code': 'PUBLISH_BUNDLE_NOT_FOUND',
          }, status: 404),
          8003 => _json({'html': '<main>Tea</main>'}, version: 'v2'),
          8004 => _json({'status': 'PASSED', 'qa_report': _pass}),
          _ => throw StateError('Unexpected request'),
        };
      }),
    );
    expect(requests.map((r) => r.url.port), [8005, 8003, 8004]);
    expect(jsonDecode(requests.first.body)['version_id'], 'v1');
    expect(jsonDecode(requests[1].body)['products'], draft['products']);
    expect(jsonDecode(requests.last.body)['version_id'], 'v2');
    expect(storage.data['issues'], ['contact.phone']);
    expect(_publishFor(tester, 'v1').onPressed, isNull);
    expect(_publishFor(tester, 'v2').onPressed, isNotNull);
  });

  testWidgets('damaged history and save errors leave the chat usable', (
    tester,
  ) async {
    final storage = _Workspace({
      'draft': {
        'products': [false],
      },
      'issues': [7],
      'versions': [
        null,
        {'id': 'broken'},
        _stored('v1', {..._fail, 'passed': true, 'critical_violations': 0}),
        _stored('v1', _pass),
        _stored('v2', _pass),
      ],
    })..failWrites = true;
    await _openChat(tester, storage);
    expect(find.text('Draft storage is unavailable.'), findsOneWidget);
    expect(find.text('Review shop details'), findsNothing);
    expect(_publishFor(tester, 'v1').onPressed, isNull);
    expect(_publishFor(tester, 'v2').onPressed, isNotNull);
    tester.state<ScaffoldState>(find.byType(Scaffold)).openDrawer();
    await tester.pumpAndSettle();
    expect(
      find.descendant(of: find.byType(Drawer), matching: find.text('v1')),
      findsOneWidget,
    );
    tester.state<ScaffoldState>(find.byType(Scaffold)).closeDrawer();
    await tester.pumpAndSettle();
    await tester.tap(find.byTooltip('New draft'));
    await tester.pumpAndSettle();
    expect(find.text('Draft storage is unavailable.'), findsOneWidget);
    expect(find.textContaining('write failed'), findsNothing);
    storage.failWrites = false;
    await tester.tap(find.byTooltip('New draft'));
    await tester.pumpAndSettle();
    expect(find.text('Draft storage is unavailable.'), findsNothing);
    expect(storage.data['versions'], hasLength(2));
  });

  test('workspace serializes saves, survives failed writes and rejects corrupt JSON', () async {
    final dir = await Directory.systemTemp.createTemp('voicefront-draft-test-');
    addTearDown(() => dir.delete(recursive: true));
    final store = DraftStore(directory: dir);
    final file = File('${dir.path}/voicefront-workspace.json');
    final data = {
      'pageLanguage': 'mr',
      'versions': [_stored('v1', _pass)],
    };
    expect(await store.load(), isEmpty);
    await Future.wait([
      store.save({'versions': []}),
      store.save(data),
    ]);
    expect(await DraftStore(directory: dir).load(), data);
    final blocked = Directory('${file.path}.tmp');
    await blocked.create();
    await expectLater(store.save({}), throwsA(isA<FileSystemException>()));
    expect(await store.load(), data);
    await blocked.delete();
    await store.save({'pageLanguage': 'hi'});
    expect(await store.load(), {'pageLanguage': 'hi'});
    expect(await File('${file.path}.tmp').exists(), isFalse);
    for (final corrupt in ['{', '[]']) {
      await file.writeAsString(corrupt);
      await expectLater(store.load(), throwsFormatException);
    }
  });

  test('preview limits navigation to the local page and HTTPS links', () {
    for (final url in [
      'about:blank',
      'about:blank#hours',
      'https://example.org/shop',
    ]) {
      expect(StorefrontPreviewScreen.allowsNavigation(url), isTrue);
    }
    for (final url in [
      'about:config',
      'data:text/html,x',
      'http://example.org',
      'file:///local',
      'javascript:void(0)',
      'https:missing-host',
    ]) {
      expect(StorefrontPreviewScreen.allowsNavigation(url), isFalse);
    }
  });
}

void _requestTests() {
  test('API configuration checks fixed URLs and key transport', () async {
    const host = String.fromEnvironment('API_HOST', defaultValue: '10.0.2.2');
    const scheme = String.fromEnvironment('API_SCHEME', defaultValue: 'http');
    const live = 'https://example.org/storefronts/v1/index.html';
    final sent = <http.Request>[];
    await http.runWithClient(
      () async {
        Future<String> publish(String key) =>
            VoiceFrontBackendService.publish('v1', 'config-test', apiKey: key);
        if (host.contains('/') || !{'http', 'https'}.contains(scheme)) {
          await expectLater(
            publish(''),
            throwsA(
              isA<BackendException>().having(
                (e) => e.errorCode,
                'code',
                'CLIENT_INVALID_API_CONFIG',
              ),
            ),
          );
          expect(sent, isEmpty);
          return;
        }
        expect(await publish('  '), live);
        expect(sent.single.url.toString(), '$scheme://$host:8005/v1/publish');
        expect(sent.single.headers.containsKey('x-api-key'), isFalse);
        if (scheme == 'http' &&
            !{'localhost', '127.0.0.1', '10.0.2.2'}.contains(host)) {
          await expectLater(
            publish('test-only'),
            throwsA(
              isA<BackendException>()
                  .having((e) => e.statusCode, 'status', 403)
                  .having((e) => e.errorCode, 'code', 'INSECURE_API_HOST'),
            ),
          );
          expect(sent, hasLength(1));
        } else {
          expect(await publish(' test-only '), live);
          expect(sent.last.headers['x-api-key'], 'test-only');
          expect(sent.last.followRedirects, isFalse);
        }
      },
      () => MockClient((request) async {
        sent.add(request);
        return _json({'live_url': live});
      }),
    );
  });

  for (final locale in languages.keys) {
    testWidgets(
      'extraction failures show local guidance in $locale and keep the brief',
      (tester) async {
        final copy = VoiceFrontCopy(locale);
        final storage = _Workspace();
        var status = 429;
        await http.runWithClient(
          () async {
            await _openChat(tester, storage, locale: locale);
            await tester.enterText(find.byType(TextField), 'Tea and coffee');
            for (final entry in {
              429: 'rateLimit',
              413: 'tooLarge',
              422: 'checkInput',
              503: 'serviceUnavailable',
              200: 'invalidResponse',
              0: 'connection',
            }.entries) {
              status = entry.key;
              await tester.tap(find.byTooltip(copy.text('send')));
              await tester.pumpAndSettle();
              expect(find.text(copy.text(entry.value)), findsOneWidget);
              expect(find.textContaining('internal detail'), findsNothing);
              expect(
                tester
                    .widget<TextField>(find.byType(TextField))
                    .controller!
                    .text,
                'Tea and coffee',
              );
            }
          },
          () => MockClient((_) async {
            if (status == 0) throw http.ClientException('internal detail');
            return _json({'message': 'internal detail'}, status: status);
          }),
        );
        expect(storage.data, isEmpty);
      },
    );
  }

  testWidgets('a request timeout releases the editor with a retry message', (
    tester,
  ) async {
    await http.runWithClient(() async {
      await _openChat(tester, _Workspace());
      await tester.enterText(find.byType(TextField), 'My shop');
      await tester.tap(find.byTooltip('Create draft'));
      await tester.pump();
      expect(find.byType(LinearProgressIndicator), findsOneWidget);
      expect(
        tester.getSemantics(find.byType(LinearProgressIndicator)),
        isSemantics(label: 'Reading shop details', isLiveRegion: true),
      );
      final message = find.descendant(
        of: find.byType(SelectionArea),
        matching: find.text('My shop'),
      );
      expect(
        tester.getSemantics(message),
        isSemantics(label: 'My shop', isTextField: false),
      );
      await tester.pump(const Duration(seconds: 31));
      await tester.pumpAndSettle();
      expect(find.textContaining('The request timed out.'), findsOneWidget);
      expect(tester.widget<TextField>(find.byType(TextField)).enabled, isTrue);
    }, () => MockClient((_) => Completer<http.Response>().future));
  });

  testWidgets('a repair allows time for a second audit and still times out', (
    tester,
  ) async {
    final storage = _Workspace({
      'versions': [_stored('v1', _fail)],
    });
    await http.runWithClient(() async {
      await _openChat(tester, storage);
      await tester.tap(find.text('Try repairs'));
      await tester.pump();
      await tester.pump(const Duration(seconds: 121));
      expect(find.text('Checking quality'), findsOneWidget);
      expect(_publishFor(tester, 'v1').onPressed, isNull);
      await tester.pump(const Duration(seconds: 120));
      await tester.pumpAndSettle();
      expect(find.text('QA unavailable'), findsOneWidget);
      expect(find.text('Run QA'), findsOneWidget);
      expect(_publishFor(tester, 'v1').onPressed, isNull);
    }, () => MockClient((_) => Completer<http.Response>().future));
  });

  for (final outcome in ['accepted', 'rejected', 'cancelled']) {
    testWidgets(
      'operator key is prompted once and kept out of history ($outcome)',
      (tester) async {
        final sent = <http.Request>[];
        final storage = _Workspace({
          'versions': [_stored('v1', _pass)],
        });
        const live = 'https://example.org/storefronts/v1/index.html';
        await http.runWithClient(
          () async {
            await _openChat(tester, storage);
            await _tap(tester, 'Publish');
            final field = find.descendant(
              of: find.byType(AlertDialog),
              matching: find.byType(TextField),
            );
            expect(tester.widget<TextField>(field).obscureText, isTrue);
            final keyInput = find.descendant(
              of: field,
              matching: find.byType(EditableText),
            );
            expect(
              tester.getSemantics(keyInput),
              isSemantics(
                label: 'Operator key',
                isTextField: true,
                isObscured: true,
                isFocused: true,
              ),
            );
            if (outcome == 'cancelled') {
              await _tap(tester, 'Cancel');
              expect(sent, hasLength(1));
            } else {
              await tester.enterText(field, 'test-only');
              await _tap(tester, 'Publish');
              expect(sent, hasLength(2));
              expect(sent.first.headers.containsKey('x-api-key'), isFalse);
              expect(sent.last.headers['x-api-key'], 'test-only');
              expect(
                sent.last.headers['x-request-id'],
                sent.first.headers['x-request-id'],
              );
              if (outcome == 'accepted') {
                expect(storage.data['versions'].single['url'], live);
                await _tap(tester, 'Publish');
                expect(sent, hasLength(3));
                expect(sent.last.headers['x-api-key'], 'test-only');
              } else {
                expect(find.textContaining('Access denied.'), findsOneWidget);
              }
            }
            expect(find.byType(AlertDialog), findsNothing);
            expect(find.textContaining('internal detail'), findsNothing);
            expect(jsonEncode(storage.data), isNot(contains('test-only')));
          },
          () => MockClient((request) async {
            sent.add(request);
            return outcome == 'accepted' && sent.length > 1
                ? _json({'live_url': live})
                : _json({
                    'error_code': 'UNAUTHORIZED',
                    'message': 'internal detail',
                  }, status: 401);
          }),
        );
      },
    );
  }

  testWidgets('an unexpected publish URL is never displayed or saved', (
    tester,
  ) async {
    final storage = _Workspace({
      'versions': [_stored('v1', _pass)],
    });
    await http.runWithClient(
      () async {
        await _openChat(tester, storage);
        await _tap(tester, 'Publish');
      },
      () => MockClient(
        (_) async => _json({
          'live_url':
              'https://example.org/storefronts/wrong-version/index.html',
        }),
      ),
    );
    expect(
      find.textContaining('Publication could not be confirmed.'),
      findsOneWidget,
    );
    expect(find.textContaining('wrong-version'), findsNothing);
    expect(storage.data['versions'].single['url'], isNull);
  });
}

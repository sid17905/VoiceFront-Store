import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:voicefront/main.dart';
import 'package:voicefront/screens/chat_screen.dart';
import 'package:voicefront/services/account_manager.dart';
import 'package:voicefront/services/copy.dart';

class _Workspace extends DraftStore {
  _Workspace([this.data = const {}]);
  Map<String, dynamic> data;

  @override
  Future<Map<String, dynamic>> load() async => data;

  @override
  Future<void> save(Map<String, dynamic> data) async {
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

http.Response _json(Object data, {String? version}) => http.Response.bytes(
  utf8.encode(jsonEncode(data)),
  200,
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

void main() {
  testWidgets('app renders the chat shell', (WidgetTester tester) async {
    await tester.pumpWidget(const VoiceFrontApp());
    await tester.pump();

    expect(find.byType(MaterialApp), findsOneWidget);
    expect(find.textContaining('VoiceFront'), findsWidgets);
  });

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

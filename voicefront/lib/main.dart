import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';

import 'screens/chat_screen.dart';
import 'theme/app_theme.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const VoiceFrontApp());
}

class VoiceFrontApp extends StatefulWidget {
  const VoiceFrontApp({super.key});

  @override
  State<VoiceFrontApp> createState() => _VoiceFrontAppState();
}

class _VoiceFrontAppState extends State<VoiceFrontApp> {
  String _locale = 'en';

  @override
  Widget build(BuildContext context) => MaterialApp(
    title: 'VoiceFront Store',
    debugShowCheckedModeBanner: false,
    theme: AppTheme.lightTheme(),
    darkTheme: AppTheme.darkTheme(),
    locale: Locale(_locale),
    supportedLocales: const [Locale('en'), Locale('hi'), Locale('mr')],
    localizationsDelegates: GlobalMaterialLocalizations.delegates,
    home: ChatScreen(
      locale: _locale,
      onLocaleChanged: (value) => setState(() => _locale = value),
    ),
  );
}

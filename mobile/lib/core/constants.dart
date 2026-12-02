import 'package:flutter/material.dart';

class AppConstants {
  // Default URL for Android Emulator (10.0.2.2 accesses host machine localhost)
  // For physical Android/iOS phone testing over Wi-Fi, change in Settings screen
  static const String defaultBaseUrl = 'http://10.0.2.2:5000';
  
  // SharedPreferences Keys
  static const String keyLanguage = 'selected_language';
  static const String keyBaseUrl = 'backend_base_url';
  static const String keyDeviceId = 'device_id';
  static const String keyThemeMode = 'selected_theme_mode';

  // Supported Locales
  static const List<Locale> supportedLocales = [
    Locale('en'), // English
    Locale('mr'), // Marathi
    Locale('hi'), // Hindi
  ];
}

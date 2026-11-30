import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';

class FirebaseConfig {
  static bool _initialized = false;
  static bool get isInitialized => _initialized;

  /// Initializes Firebase with platform-appropriate configurations.
  /// Gracefully catches errors if configuration files (google-services.json) are not yet placed.
  static Future<bool> initialize() async {
    if (_initialized) return true;

    try {
      if (Firebase.apps.isNotEmpty) {
        _initialized = true;
        return true;
      }

      // Default options for web or Android/iOS
      // In production, flutterfire configure generates firebase_options.dart
      if (kIsWeb) {
        await Firebase.initializeApp(
          options: const FirebaseOptions(
            apiKey: "AIzaSyAgroSmartDemoApiKeyReplaceWithYours",
            appId: "1:123456789:web:agrosmartdemo",
            messagingSenderId: "123456789",
            projectId: "agrosmart-ai",
            authDomain: "agrosmart-ai.firebaseapp.com",
            storageBucket: "agrosmart-ai.appspot.com",
          ),
        );
      } else {
        // Native Android / iOS picks up google-services.json / GoogleService-Info.plist automatically
        await Firebase.initializeApp();
      }
      _initialized = true;
      debugPrint('[FirebaseConfig] Firebase successfully initialized.');
      return true;
    } catch (e) {
      debugPrint('[FirebaseConfig] Firebase initialization notice: $e');
      // If native configuration is pending, we allow initialization with fallback options
      try {
        await Firebase.initializeApp(
          options: const FirebaseOptions(
            apiKey: "AIzaSyAgroSmartDemoApiKeyReplaceWithYours",
            appId: "1:123456789:android:agrosmartdemo",
            messagingSenderId: "123456789",
            projectId: "agrosmart-ai",
            storageBucket: "agrosmart-ai.appspot.com",
          ),
        );
        _initialized = true;
        debugPrint('[FirebaseConfig] Initialized Firebase with fallback configuration.');
        return true;
      } catch (fallbackError) {
        debugPrint('[FirebaseConfig] Fallback initialization error: $fallbackError');
        return false;
      }
    }
  }
}

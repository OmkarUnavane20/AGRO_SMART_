import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';

class FirebaseConfig {
  static bool _initialized = false;
  static bool get isInitialized => _initialized;

  /// Android/Web options derived from google-services.json for project `agrosmart-1d7b1`.
  static const FirebaseOptions _androidOptions = FirebaseOptions(
    apiKey: 'AIzaSyD83E9AyfDDorshq_fi18tjiw88m7WyVrs',
    appId: '1:541225376323:android:11329fd3052be81e5912f6',
    messagingSenderId: '541225376323',
    projectId: 'agrosmart-1d7b1',
    storageBucket: 'agrosmart-1d7b1.firebasestorage.app',
  );

  /// Initializes Firebase with platform-appropriate configurations.
  static Future<bool> initialize() async {
    if (_initialized) return true;

    try {
      if (Firebase.apps.isNotEmpty) {
        _initialized = true;
        return true;
      }

      if (kIsWeb) {
        await Firebase.initializeApp(
          options: const FirebaseOptions(
            apiKey: 'AIzaSyD83E9AyfDDorshq_fi18tjiw88m7WyVrs',
            appId: '1:541225376323:android:11329fd3052be81e5912f6',
            messagingSenderId: '541225376323',
            projectId: 'agrosmart-1d7b1',
            authDomain: 'agrosmart-1d7b1.firebaseapp.com',
            storageBucket: 'agrosmart-1d7b1.firebasestorage.app',
          ),
        );
      } else {
        // Native Android / iOS reads google-services.json / GoogleService-Info.plist
        await Firebase.initializeApp();
      }
      _initialized = true;
      debugPrint('[FirebaseConfig] Firebase successfully initialized.');
      return true;
    } catch (e) {
      debugPrint('[FirebaseConfig] Native Firebase initialization failed, trying explicit options: $e');
      try {
        await Firebase.initializeApp(options: _androidOptions);
        _initialized = true;
        debugPrint('[FirebaseConfig] Initialized Firebase with project options.');
        return true;
      } catch (fallbackError) {
        debugPrint('[FirebaseConfig] Firebase initialization error: $fallbackError');
        return false;
      }
    }
  }
}

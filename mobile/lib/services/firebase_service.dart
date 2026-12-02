import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';
import '../models/user_model.dart';

class FirebaseService {
  bool get isAvailable => Firebase.apps.isNotEmpty;

  FirebaseAuth get _auth => FirebaseAuth.instance;
  FirebaseFirestore get _firestore => FirebaseFirestore.instance;

  Stream<User?> get authStateChanges =>
      isAvailable ? _auth.authStateChanges() : const Stream<User?>.empty();

  User? get currentUser => isAvailable ? _auth.currentUser : null;

  /// Retrieves the current user's Firebase ID token for API authentication.
  Future<String?> getIdToken({bool forceRefresh = false}) async {
    final user = currentUser;
    if (user == null) return null;
    return await user.getIdToken(forceRefresh);
  }

  /// Sign in using Firebase Email & Password.
  Future<UserCredential> signInWithEmailAndPassword({
    required String email,
    required String password,
  }) async {
    return await _auth.signInWithEmailAndPassword(
      email: email.trim().toLowerCase(),
      password: password,
    );
  }

  /// Register new user in Firebase Authentication.
  Future<UserCredential> registerWithEmailAndPassword({
    required String email,
    required String password,
    required String displayName,
  }) async {
    final cred = await _auth.createUserWithEmailAndPassword(
      email: email.trim().toLowerCase(),
      password: password,
    );
    if (cred.user != null) {
      await cred.user!.updateDisplayName(displayName);
    }
    return cred;
  }

  /// Sends Firebase password reset link to user email.
  Future<void> sendPasswordResetEmail(String email) async {
    await _auth.sendPasswordResetEmail(email: email.trim().toLowerCase());
  }

  /// Fetches user profile document directly from Cloud Firestore: users/{uid}
  Future<UserModel?> getUserProfile(String uid) async {
    if (!isAvailable) return null;
    try {
      final doc = await _firestore.collection('users').doc(uid).get();
      if (doc.exists && doc.data() != null) {
        return UserModel.fromMap(doc.data()!, fallbackUid: uid);
      }
    } catch (e) {
      debugPrint('[FirebaseService] Could not fetch profile directly from Firestore: $e');
    }
    return null;
  }

  /// Signs out the user from Firebase.
  Future<void> signOut() async {
    if (!isAvailable) return;
    await _auth.signOut();
  }
}

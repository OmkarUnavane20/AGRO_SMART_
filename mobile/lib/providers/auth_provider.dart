import 'dart:async';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../models/user_model.dart';
import '../services/auth_service.dart';

enum AuthStatus {
  initial,
  authenticating,
  authenticated,
  unauthenticated,
  accountDisabled,
  error,
}

class AuthProvider extends ChangeNotifier {
  final AuthService _authService = AuthService();
  StreamSubscription<User?>? _authSubscription;

  UserModel? _currentUser;
  AuthStatus _status = AuthStatus.initial;
  String? _errorMessage;

  UserModel? get currentUser => _currentUser;
  AuthStatus get status => _status;
  String? get errorMessage => _errorMessage;

  bool get isAuthenticated => _status == AuthStatus.authenticated && _currentUser != null;
  bool get isFarmer => _currentUser?.isFarmer ?? false;
  bool get isAdmin => _currentUser?.isAdmin ?? false;
  bool get isAccountDisabled => _status == AuthStatus.accountDisabled || (_currentUser?.isDisabled ?? false);

  AuthProvider() {
    _initAuthStateListener();
  }

  void _initAuthStateListener() {
    _authSubscription = _authService.firebase.authStateChanges.listen((User? user) async {
      if (user == null) {
        _currentUser = null;
        _status = AuthStatus.unauthenticated;
        notifyListeners();
      } else {
        await checkCurrentUser();
      }
    });
  }

  /// Verifies current user profile from backend
  Future<void> checkCurrentUser() async {
    try {
      final profile = await _authService.getCurrentUser();
      if (profile == null) {
        _currentUser = null;
        _status = AuthStatus.unauthenticated;
      } else if (profile.isDisabled) {
        _currentUser = profile;
        _status = AuthStatus.accountDisabled;
      } else {
        _currentUser = profile;
        _status = AuthStatus.authenticated;
      }
    } catch (e) {
      debugPrint('[AuthProvider] checkCurrentUser error: $e');
      _status = AuthStatus.unauthenticated;
    } finally {
      notifyListeners();
    }
  }

  /// Farmer Sign In
  Future<bool> loginFarmer({required String email, required String password}) async {
    _status = AuthStatus.authenticating;
    _errorMessage = null;
    notifyListeners();

    try {
      final user = await _authService.loginFarmer(email: email, password: password);
      _currentUser = user;
      _status = AuthStatus.authenticated;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = e.toString();
      if (_errorMessage?.contains('deactivated') == true || _errorMessage?.contains('disabled') == true) {
        _status = AuthStatus.accountDisabled;
      } else {
        _status = AuthStatus.error;
      }
      notifyListeners();
      return false;
    }
  }

  /// Farmer Registration
  Future<bool> registerFarmer({
    required String fullName,
    required String email,
    required String mobileNumber,
    required String password,
    String? village,
    String? district,
    String? state,
  }) async {
    _status = AuthStatus.authenticating;
    _errorMessage = null;
    notifyListeners();

    try {
      final user = await _authService.registerFarmer(
        fullName: fullName,
        email: email,
        mobileNumber: mobileNumber,
        password: password,
        village: village,
        district: district,
        state: state,
      );
      _currentUser = user;
      _status = AuthStatus.authenticated;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = e.toString();
      _status = AuthStatus.error;
      notifyListeners();
      return false;
    }
  }

  /// Administrator Sign In
  Future<bool> loginAdmin({required String email, required String password}) async {
    _status = AuthStatus.authenticating;
    _errorMessage = null;
    notifyListeners();

    try {
      final admin = await _authService.loginAdmin(email: email, password: password);
      _currentUser = admin;
      _status = AuthStatus.authenticated;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = e.toString();
      _status = AuthStatus.error;
      notifyListeners();
      return false;
    }
  }

  /// Password Reset
  Future<void> sendPasswordReset(String email) async {
    await _authService.sendPasswordReset(email);
  }

  /// Logout
  Future<void> logout() async {
    _status = AuthStatus.authenticating;
    notifyListeners();
    await _authService.logout();
    _currentUser = null;
    _status = AuthStatus.unauthenticated;
    _errorMessage = null;
    notifyListeners();
  }

  void clearError() {
    _errorMessage = null;
    if (_status == AuthStatus.error) {
      _status = AuthStatus.unauthenticated;
      notifyListeners();
    }
  }

  @override
  void dispose() {
    _authSubscription?.cancel();
    super.dispose();
  }
}

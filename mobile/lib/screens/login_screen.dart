import 'package:flutter/material.dart';
import 'auth/farmer_login_screen.dart';

// Backwards compatibility alias for FarmerLoginScreen
class LoginScreen extends StatelessWidget {
  const LoginScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return const FarmerLoginScreen();
  }
}

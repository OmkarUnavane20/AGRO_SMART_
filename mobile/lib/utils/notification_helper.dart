import 'package:flutter/material.dart';
import 'package:another_flushbar/flushbar.dart';

class NotificationHelper {
  static void show(
    BuildContext context,
    String message, {
    bool isError = false,
  }) {
    Flushbar(
      message: message,
      flushbarPosition: FlushbarPosition.TOP,
      backgroundColor: isError ? Colors.red : Colors.green,
      duration: const Duration(seconds: 3),
      margin: const EdgeInsets.all(12),
      borderRadius: BorderRadius.circular(12),
      icon: Icon(
        isError ? Icons.error : Icons.check_circle,
        color: Colors.white,
      ),
    ).show(context);
  }
}
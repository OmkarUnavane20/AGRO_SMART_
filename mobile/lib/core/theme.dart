import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

/// Semantic theme extension providing exact Light & Dark agricultural palette tokens.
@immutable
class AgroColors extends ThemeExtension<AgroColors> {
  final Color primary;
  final Color secondary;
  final Color background;
  final Color surface;
  final Color secondarySurface;
  final Color softGreen;
  final Color primaryText;
  final Color secondaryText;
  final Color border;
  final Color accent;
  final Color warningBg;
  final Color warningBorder;
  final Color warningText;
  final Color errorBg;
  final Color errorBorder;
  final Color errorText;

  const AgroColors({
    required this.primary,
    required this.secondary,
    required this.background,
    required this.surface,
    required this.secondarySurface,
    required this.softGreen,
    required this.primaryText,
    required this.secondaryText,
    required this.border,
    required this.accent,
    required this.warningBg,
    required this.warningBorder,
    required this.warningText,
    required this.errorBg,
    required this.errorBorder,
    required this.errorText,
  });

  static const light = AgroColors(
    primary: Color(0xFF4CAF50),
    secondary: Color(0xFF81C784),
    background: Color(0xFFF8FAF7),
    surface: Color(0xFFFFFFFF),
    secondarySurface: Color(0xFFE8F5E9),
    softGreen: Color(0xFFE8F5E9),
    primaryText: Color(0xFF26352B),
    secondaryText: Color(0xFF718071),
    border: Color(0xFFE5EDE5),
    accent: Color(0xFFF57F17),
    warningBg: Color(0xFFFFF8E1),
    warningBorder: Color(0xFFFFCA28),
    warningText: Color(0xFFE65100),
    errorBg: Color(0xFFFFEBEE),
    errorBorder: Color(0xFFEF9A9A),
    errorText: Color(0xFFB71C1C),
  );

  static const dark = AgroColors(
    primary: Color(0xFF81C784),
    secondary: Color(0xFFA5D6A7),
    background: Color(0xFF18231D),
    surface: Color(0xFF24342A),
    secondarySurface: Color(0xFF2D4033),
    softGreen: Color(0xFF2D4033),
    primaryText: Color(0xFFF1F8F2),
    secondaryText: Color(0xFFB0C2B3),
    border: Color(0xFF3B5040),
    accent: Color(0xFFF9C74F),
    warningBg: Color(0xFF332D1B),
    warningBorder: Color(0xFF8C6D1F),
    warningText: Color(0xFFF9C74F),
    errorBg: Color(0xFF3B1F21),
    errorBorder: Color(0xFF8C3B40),
    errorText: Color(0xFFFFB4AB),
  );

  @override
  AgroColors copyWith({
    Color? primary,
    Color? secondary,
    Color? background,
    Color? surface,
    Color? secondarySurface,
    Color? softGreen,
    Color? primaryText,
    Color? secondaryText,
    Color? border,
    Color? accent,
    Color? warningBg,
    Color? warningBorder,
    Color? warningText,
    Color? errorBg,
    Color? errorBorder,
    Color? errorText,
  }) {
    return AgroColors(
      primary: primary ?? this.primary,
      secondary: secondary ?? this.secondary,
      background: background ?? this.background,
      surface: surface ?? this.surface,
      secondarySurface: secondarySurface ?? this.secondarySurface,
      softGreen: softGreen ?? this.softGreen,
      primaryText: primaryText ?? this.primaryText,
      secondaryText: secondaryText ?? this.secondaryText,
      border: border ?? this.border,
      accent: accent ?? this.accent,
      warningBg: warningBg ?? this.warningBg,
      warningBorder: warningBorder ?? this.warningBorder,
      warningText: warningText ?? this.warningText,
      errorBg: errorBg ?? this.errorBg,
      errorBorder: errorBorder ?? this.errorBorder,
      errorText: errorText ?? this.errorText,
    );
  }

  @override
  AgroColors lerp(ThemeExtension<AgroColors>? other, double t) {
    if (other is! AgroColors) return this;
    return AgroColors(
      primary: Color.lerp(primary, other.primary, t)!,
      secondary: Color.lerp(secondary, other.secondary, t)!,
      background: Color.lerp(background, other.background, t)!,
      surface: Color.lerp(surface, other.surface, t)!,
      secondarySurface: Color.lerp(secondarySurface, other.secondarySurface, t)!,
      softGreen: Color.lerp(softGreen, other.softGreen, t)!,
      primaryText: Color.lerp(primaryText, other.primaryText, t)!,
      secondaryText: Color.lerp(secondaryText, other.secondaryText, t)!,
      border: Color.lerp(border, other.border, t)!,
      accent: Color.lerp(accent, other.accent, t)!,
      warningBg: Color.lerp(warningBg, other.warningBg, t)!,
      warningBorder: Color.lerp(warningBorder, other.warningBorder, t)!,
      warningText: Color.lerp(warningText, other.warningText, t)!,
      errorBg: Color.lerp(errorBg, other.errorBg, t)!,
      errorBorder: Color.lerp(errorBorder, other.errorBorder, t)!,
      errorText: Color.lerp(errorText, other.errorText, t)!,
    );
  }
}

class AppTheme {
  // Light Color Palette
  static const Color primaryGreen = Color(0xFF4CAF50);
  static const Color secondaryGreen = Color(0xFF81C784);
  static const Color softGreen = Color(0xFFE8F5E9);
  static const Color backgroundLight = Color(0xFFF8FAF7);
  static const Color surfaceLight = Color(0xFFFFFFFF);
  static const Color primaryTextLight = Color(0xFF26352B);
  static const Color secondaryTextLight = Color(0xFF718071);
  static const Color cardBorder = Color(0xFFE5EDE5);

  // Dark Color Palette (comfortable deep forest green, never pure black)
  static const Color darkPrimaryGreen = Color(0xFF81C784);
  static const Color darkSecondaryGreen = Color(0xFFA5D6A7);
  static const Color backgroundDark = Color(0xFF18231D);
  static const Color surfaceDark = Color(0xFF24342A);
  static const Color secondarySurfaceDark = Color(0xFF2D4033);
  static const Color primaryTextDark = Color(0xFFF1F8F2);
  static const Color secondaryTextDark = Color(0xFFB0C2B3);
  static const Color borderDark = Color(0xFF3B5040);
  static const Color accentGold = Color(0xFFF9C74F);

  /// Helper to read semantic theme tokens cleanly inside any widget.
  static AgroColors colors(BuildContext context) {
    return Theme.of(context).extension<AgroColors>() ??
        (Theme.of(context).brightness == Brightness.dark ? AgroColors.dark : AgroColors.light);
  }

  static bool isDark(BuildContext context) => Theme.of(context).brightness == Brightness.dark;

  static ThemeData lightTheme = ThemeData(
    useMaterial3: true,
    brightness: Brightness.light,
    extensions: const [AgroColors.light],
    colorScheme: const ColorScheme.light(
      primary: primaryGreen,
      onPrimary: Colors.white,
      secondary: secondaryGreen,
      onSecondary: primaryTextLight,
      tertiary: Color(0xFFF57F17),
      surface: surfaceLight,
      onSurface: primaryTextLight,
      onSurfaceVariant: secondaryTextLight,
      surfaceContainerHighest: softGreen,
      outline: cardBorder,
    ),
    scaffoldBackgroundColor: backgroundLight,
    textTheme: GoogleFonts.notoSansDevanagariTextTheme(ThemeData.light().textTheme).apply(
      bodyColor: primaryTextLight,
      displayColor: primaryTextLight,
    ),
    appBarTheme: const AppBarTheme(
      backgroundColor: primaryGreen,
      foregroundColor: Colors.white,
      elevation: 1,
      centerTitle: true,
      titleTextStyle: TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: Colors.white),
    ),
    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        backgroundColor: primaryGreen,
        foregroundColor: Colors.white,
        minimumSize: const Size.fromHeight(54),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
        textStyle: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold),
        elevation: 1,
      ),
    ),
    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        foregroundColor: primaryGreen,
        minimumSize: const Size.fromHeight(50),
        side: const BorderSide(color: primaryGreen, width: 1.8),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
        textStyle: const TextStyle(fontSize: 15, fontWeight: FontWeight.w600),
      ),
    ),
    cardTheme: CardThemeData(
      color: surfaceLight,
      elevation: 1.5,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: const BorderSide(color: cardBorder, width: 1),
      ),
      margin: const EdgeInsets.symmetric(vertical: 8, horizontal: 4),
    ),
    dividerTheme: const DividerThemeData(color: cardBorder, thickness: 1),
    dialogTheme: DialogThemeData(
      backgroundColor: surfaceLight,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
    ),
    bottomSheetTheme: const BottomSheetThemeData(
      backgroundColor: surfaceLight,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
    ),
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: surfaceLight,
      labelStyle: const TextStyle(color: secondaryTextLight),
      hintStyle: const TextStyle(color: secondaryTextLight),
      contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 16),
      border: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: cardBorder)),
      enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: cardBorder)),
      focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: primaryGreen, width: 2)),
    ),
  );

  static ThemeData darkTheme = ThemeData(
    useMaterial3: true,
    brightness: Brightness.dark,
    extensions: const [AgroColors.dark],
    colorScheme: const ColorScheme.dark(
      primary: darkPrimaryGreen,
      onPrimary: Color(0xFF102016),
      secondary: darkSecondaryGreen,
      onSecondary: Color(0xFF102016),
      tertiary: accentGold,
      surface: surfaceDark,
      onSurface: primaryTextDark,
      onSurfaceVariant: secondaryTextDark,
      surfaceContainerHighest: secondarySurfaceDark,
      outline: borderDark,
    ),
    scaffoldBackgroundColor: backgroundDark,
    textTheme: GoogleFonts.notoSansDevanagariTextTheme(ThemeData.dark().textTheme).apply(
      bodyColor: primaryTextDark,
      displayColor: primaryTextDark,
    ),
    appBarTheme: const AppBarTheme(
      backgroundColor: surfaceDark,
      foregroundColor: primaryTextDark,
      elevation: 0,
      centerTitle: true,
      titleTextStyle: TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: primaryTextDark),
    ),
    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        backgroundColor: darkPrimaryGreen,
        foregroundColor: const Color(0xFF102016),
        minimumSize: const Size.fromHeight(54),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
        textStyle: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold),
        elevation: 1,
      ),
    ),
    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        foregroundColor: darkPrimaryGreen,
        minimumSize: const Size.fromHeight(50),
        side: const BorderSide(color: darkPrimaryGreen, width: 1.6),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
        textStyle: const TextStyle(fontSize: 15, fontWeight: FontWeight.w600),
      ),
    ),
    cardTheme: CardThemeData(
      color: surfaceDark,
      elevation: 2,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: const BorderSide(color: borderDark, width: 1),
      ),
      margin: const EdgeInsets.symmetric(vertical: 8, horizontal: 4),
    ),
    dividerTheme: const DividerThemeData(color: borderDark, thickness: 1),
    dialogTheme: DialogThemeData(
      backgroundColor: surfaceDark,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
    ),
    bottomSheetTheme: const BottomSheetThemeData(
      backgroundColor: surfaceDark,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
    ),
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: secondarySurfaceDark,
      labelStyle: const TextStyle(color: secondaryTextDark),
      hintStyle: const TextStyle(color: secondaryTextDark),
      contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 16),
      border: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: borderDark)),
      enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: borderDark)),
      focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: darkPrimaryGreen, width: 2)),
    ),
  );
}

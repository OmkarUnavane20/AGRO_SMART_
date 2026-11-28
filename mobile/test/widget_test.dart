import 'package:flutter_test/flutter_test.dart';
import 'package:provider/provider.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:mobile/main.dart';
import 'package:mobile/providers/locale_provider.dart';
import 'package:mobile/providers/server_provider.dart';
import 'package:mobile/providers/weather_provider.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  testWidgets('Smart Agriculture App loads and renders splash and language choices', (WidgetTester tester) async {
    SharedPreferences.setMockInitialValues({});

    await tester.pumpWidget(
      MultiProvider(
        providers: [
          ChangeNotifierProvider(create: (_) => LocaleProvider()),
          ChangeNotifierProvider(create: (_) => ServerProvider()),
          ChangeNotifierProvider(create: (_) => WeatherProvider()),
        ],
        child: const SmartAgriApp(),
      ),
    );

    await tester.pumpAndSettle();

    // Verify Title and Language buttons render
    expect(find.text('Smart Agriculture Assistant'), findsOneWidget);
    expect(find.text('English'), findsOneWidget);
    expect(find.text('मराठी'), findsOneWidget);
    expect(find.text('हिन्दी'), findsOneWidget);
  });
}

import 'package:flutter/material.dart';
import '../l10n/app_localizations.dart';
import 'package:provider/provider.dart';
import '../core/theme.dart';
import '../providers/locale_provider.dart';
import '../providers/weather_provider.dart';
import 'crop_screen.dart';
import 'disease_screen.dart';
import 'price_screen.dart';
import 'irrigation_screen.dart';
import 'weather_screen.dart';
import 'chatbot_screen.dart';
import 'settings_screen.dart';
import 'profile_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final loc = Provider.of<LocaleProvider>(context, listen: false).languageCode;
      Provider.of<WeatherProvider>(context, listen: false).fetchWeather(lang: loc);
    });
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;
    final weatherProv = Provider.of<WeatherProvider>(context);

    return Scaffold(
     appBar: AppBar(
  backgroundColor: const Color(0xFF1B5E20),
  foregroundColor: Colors.white,
  centerTitle: true,

  leading: IconButton(
    icon: const Icon(Icons.person_outline, color: Colors.white, size: 28),
    tooltip: 'Profile',
    onPressed: () {
      Navigator.push(
        context,
        MaterialPageRoute(builder: (_) => const ProfileScreen()),
      );
    },
  ),

  title: Text(
    l10n.appTitle,
    style: const TextStyle(
      color: Colors.white,
      fontSize: 30,
      fontWeight: FontWeight.bold,
      letterSpacing: 1.2,
    ),
  ),

  actions: [
    IconButton(
      icon: const Icon(
        Icons.settings,
        color: Colors.white,
        size: 28,
      ),
      tooltip: l10n.settings,
      onPressed: () {
        Navigator.push(
          context,
          MaterialPageRoute(
            builder: (_) => const SettingsScreen(),
          ),
        );
      },
    ),
  ],
),


      body: RefreshIndicator(
        onRefresh: () async {
          final loc = Provider.of<LocaleProvider>(context, listen: false).languageCode;
          await weatherProv.fetchWeather(lang: loc);
        },
        child: SingleChildScrollView(
          physics: const AlwaysScrollableScrollPhysics(),
          padding: const EdgeInsets.symmetric(horizontal: 16.0, vertical: 12.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              // Welcome header
              Text(
                l10n.welcomeFarmer,
                style: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold, color: AppTheme.primaryGreen),
              ),
              const SizedBox(height: 10),

              // Weather Summary Card
              _buildWeatherSummary(context, l10n, weatherProv),

              const SizedBox(height: 16),
              Text(
                l10n.exploreModules,
                style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Colors.black87),
              ),
              const SizedBox(height: 12),

              // 6 Modules Grid
              GridView.count(
                crossAxisCount: 2,
                shrinkWrap: true,
                physics: const NeverScrollableScrollPhysics(),
                mainAxisSpacing: 12,
                crossAxisSpacing: 12,
                childAspectRatio: 0.95,
                children: [
                  _buildModuleCard(
                    title: l10n.cropRecommendation,
                    icon: Icons.grass,
                    color: const Color(0xFF2E7D32),
                    onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const CropScreen())),
                  ),
                  _buildModuleCard(
                    title: l10n.diseaseDetection,
                    icon: Icons.camera_alt,
                    color: const Color(0xFFC62828),
                    onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const DiseaseScreen())),
                  ),
                  _buildModuleCard(
                    title: l10n.pricePrediction,
                    icon: Icons.trending_up,
                    color: const Color(0xFFE65100),
                    onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const PriceScreen())),
                  ),
                  _buildModuleCard(
                    title: l10n.irrigationAssistance,
                    icon: Icons.water_drop,
                    color: const Color(0xFF0277BD),
                    onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const IrrigationScreen())),
                  ),
                  _buildModuleCard(
                    title: l10n.weatherForecast,
                    icon: Icons.wb_sunny,
                    color: const Color(0xFFF9A825),
                    onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const WeatherScreen())),
                  ),
                  _buildModuleCard(
                    title: l10n.aiChatbot,
                    icon: Icons.chat,
                    color: const Color(0xFF6A1B9A),
                    onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const ChatbotScreen())),
                  ),
                ],
              ),
              const SizedBox(height: 16),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildWeatherSummary(BuildContext context, AppLocalizations l10n, WeatherProvider wp) {
    if (wp.isLoading) {
      return Card(
        child: Padding(
          padding: const EdgeInsets.all(20.0),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const SizedBox(width: 24, height: 24, child: CircularProgressIndicator(strokeWidth: 2)),
              const SizedBox(width: 14),
              Text(l10n.loading),
            ],
          ),
        ),
      );
    }

    final data = wp.weatherData;
    final temp = data != null ? "${data['temp']}°C" : "28.5°C";
    final condition = data != null ? data['condition'] ?? "Clear" : "Clear";
    final humidity = data != null ? "${data['humidity']}%" : "65%";
    final city = data != null ? data['city'] ?? "Local Field" : "Local Field";
    final rainInfo = data != null ? data['rain_forecast_24h'] : null;
    final bool rainExpected = rainInfo != null && rainInfo['expected'] == true;

    return InkWell(
      onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const WeatherScreen())),
      borderRadius: BorderRadius.circular(16),
      child: Container(
        padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(
          gradient: const LinearGradient(
            colors: [Color(0xFF2E7D32), Color(0xFF43A047)],
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
          ),
          borderRadius: BorderRadius.circular(16),
          boxShadow: [
            BoxShadow(color: Colors.green.withValues(alpha: 0.3), blurRadius: 8, offset: const Offset(0, 4)),
          ],
        ),
        child: Column(
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      city,
                      style: const TextStyle(color: Colors.white70, fontSize: 13, fontWeight: FontWeight.w500),
                    ),
                    const SizedBox(height: 2),
                    Text(
                      temp,
                      style: const TextStyle(color: Colors.white, fontSize: 32, fontWeight: FontWeight.bold),
                    ),
                    Text(
                      condition,
                      style: const TextStyle(color: Colors.white, fontSize: 16, fontWeight: FontWeight.w500),
                    ),
                  ],
                ),
                Column(
                  crossAxisAlignment: CrossAxisAlignment.end,
                  children: [
                    const Icon(Icons.cloud_queue, size: 48, color: Colors.white),
                    const SizedBox(height: 4),
                    Text(
                      "${l10n.humidity}: $humidity",
                      style: const TextStyle(color: Colors.white70, fontSize: 13),
                    ),
                  ],
                ),
              ],
            ),
            const Divider(color: Colors.white24, height: 20),
            Row(
              children: [
                Icon(
                  rainExpected ? Icons.umbrella : Icons.wb_sunny_outlined,
                  size: 18,
                  color: rainExpected ? Colors.lightBlueAccent : Colors.amberAccent,
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: Text(
                    rainExpected ? l10n.rainExpected : l10n.noRainExpected,
                    style: const TextStyle(color: Colors.white, fontSize: 13, fontWeight: FontWeight.w500),
                  ),
                ),
                const Icon(Icons.arrow_forward_ios, size: 14, color: Colors.white70),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildModuleCard({
    required String title,
    required IconData icon,
    required Color color,
    required VoidCallback onTap,
  }) {
    return Card(
      elevation: 3,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(16),
        child: Padding(
          padding: const EdgeInsets.all(14.0),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: color.withValues(alpha: 0.12),
                  shape: BoxShape.circle,
                ),
                child: Icon(icon, size: 36, color: color),
              ),
              const SizedBox(height: 12),
              Text(
                title,
                textAlign: TextAlign.center,
                maxLines: 2,
                overflow: TextOverflow.ellipsis,
                style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.black87),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

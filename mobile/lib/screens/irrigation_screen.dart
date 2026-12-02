import 'package:flutter/material.dart';
import '../l10n/app_localizations.dart';
import 'package:provider/provider.dart';
import '../core/api_client.dart';
import '../core/theme.dart';
import '../providers/locale_provider.dart';
import '../providers/weather_provider.dart';
import '../widgets/disclaimer_banner.dart';

class IrrigationScreen extends StatefulWidget {
  const IrrigationScreen({super.key});

  @override
  State<IrrigationScreen> createState() => _IrrigationScreenState();
}

class _IrrigationScreenState extends State<IrrigationScreen> {
  String _selectedCrop = 'wheat';
  double _soilMoisture = 35.0;
  bool _isLoading = false;
  String? _errorMessage;
  Map<String, dynamic>? _adviceData;

  List<dynamic> _cropList = [
    {"key": "wheat", "name": "Wheat (गहू / गेहूं)"},
    {"key": "rice", "name": "Rice (भात / धान)"},
    {"key": "tomato", "name": "Tomato (टोमॅटो / टमाटर)"},
    {"key": "cotton", "name": "Cotton (कापूस / कपास)"},
    {"key": "maize", "name": "Maize (मका / मक्का)"},
    {"key": "sugarcane", "name": "Sugarcane (ऊस / गन्ना)"},
    {"key": "potato", "name": "Potato (बटाटा / आलू)"},
    {"key": "banana", "name": "Banana (केळी / केला)"},
    {"key": "grapes", "name": "Grapes (द्राक्षे / अंगूर)"},
    {"key": "onion", "name": "Onion (कांदा / प्याज)"},
    {"key": "soybean", "name": "Soybean (सोयाबीन)"},
    {"key": "chickpea", "name": "Chickpea (हरभरा / चना)"},
  ];

  @override
  void initState() {
    super.initState();
    _loadCrops();
  }

  Future<void> _loadCrops() async {
    final lang = Provider.of<LocaleProvider>(context, listen: false).languageCode;
    try {
      final res = await ApiClient.get('/api/irrigation/crops', queryParams: {'lang': lang});
      if (res['success'] == true && res['data'] is List) {
        setState(() {
          _cropList = res['data'];
          if (_cropList.isNotEmpty) {
            _selectedCrop = _cropList.first['key'];
          }
        });
      }
    } catch (_) {}
  }

  Future<void> _getAdvice() async {
    final lang = Provider.of<LocaleProvider>(context, listen: false).languageCode;
    final wp = Provider.of<WeatherProvider>(context, listen: false);

    setState(() {
      _isLoading = true;
      _errorMessage = null;
    });

    try {
      final res = await ApiClient.post('/api/irrigation/suggest', {
        'crop': _selectedCrop,
        'soil_moisture': _soilMoisture,
        'lat': wp.currentLat,
        'lon': wp.currentLon,
        'lang': lang,
      });

      if (res['success'] == true) {
        setState(() {
          _adviceData = res['data'];
        });
      } else {
        setState(() => _errorMessage = res['error'] ?? 'Failed to get advisory');
      }
    } catch (e) {
      setState(() => _errorMessage = e.toString());
    } finally {
      setState(() => _isLoading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;
    final colors = AppTheme.colors(context);

    return Scaffold(
      appBar: AppBar(title: Text(l10n.irrigationTitle)),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(l10n.irrigationSubtitle, style: TextStyle(fontSize: 14, color: colors.secondaryText)),
            const SizedBox(height: 14),

            // Inputs Card
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(l10n.selectCrop, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
                    const SizedBox(height: 8),
                    DropdownButtonFormField<String>(
                      initialValue: _selectedCrop,
                      decoration: const InputDecoration(contentPadding: EdgeInsets.symmetric(horizontal: 12, vertical: 10)),
                      items: _cropList.map<DropdownMenuItem<String>>((c) {
                        return DropdownMenuItem<String>(
                          value: c['key'],
                          child: Text(c['name'] ?? c['key']),
                        );
                      }).toList(),
                      onChanged: (val) {
                        if (val != null) setState(() => _selectedCrop = val);
                      },
                    ),
                    const SizedBox(height: 16),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Text(l10n.soilMoistureLevel, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
                        Text(
                          "${_soilMoisture.toStringAsFixed(1)}%",
                          style: TextStyle(fontWeight: FontWeight.bold, fontSize: 18, color: colors.primary),
                        ),
                      ],
                    ),
                    Slider(
                      value: _soilMoisture,
                      min: 0,
                      max: 100,
                      divisions: 100,
                      activeColor: colors.primary,
                      onChanged: (val) => setState(() => _soilMoisture = val),
                    ),
                  ],
                ),
              ),
            ),

            const SizedBox(height: 14),

            ElevatedButton(
              onPressed: _isLoading ? null : _getAdvice,
              child: _isLoading
                  ? SizedBox(
                      height: 24,
                      width: 24,
                      child: CircularProgressIndicator(
                        color: Theme.of(context).colorScheme.onPrimary,
                        strokeWidth: 2,
                      ),
                    )
                  : Text(l10n.getAdviceButton),
            ),

            if (_errorMessage != null) ...[
              const SizedBox(height: 12),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: colors.errorBg,
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: colors.errorBorder),
                ),
                child: Text(_errorMessage!, style: TextStyle(color: colors.errorText)),
              ),
            ],

            if (_adviceData != null) ...[
              const SizedBox(height: 16),
              _buildAdvisoryResultCard(_adviceData!, l10n),
            ],

            const SizedBox(height: 24),
          ],
        ),
      ),
    );
  }

  Widget _buildAdvisoryResultCard(Map<String, dynamic> data, AppLocalizations l10n) {
    final colors = AppTheme.colors(context);
    final isDark = AppTheme.isDark(context);
    final statusKey = data['status_code'] ?? 'no_irrigation';
    final statusText = data['status'] ?? '';
    final List<dynamic> reasons = data['reasons'] ?? [];
    final disclaimer = data['disclaimer'] ?? l10n.irrigationDisclaimer;

    Color badgeColor;
    IconData badgeIcon;
    if (statusKey == 'irrigate_now') {
      badgeColor = isDark ? colors.accent : Colors.orange.shade800;
      badgeIcon = Icons.warning_rounded;
    } else if (statusKey == 'irrigate_later') {
      badgeColor = isDark ? const Color(0xFF64B5F6) : Colors.blue.shade700;
      badgeIcon = Icons.schedule;
    } else {
      badgeColor = colors.primary;
      badgeIcon = Icons.check_circle_outline;
    }

    return Card(
      elevation: 3,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Container(
                  padding: const EdgeInsets.all(10),
                  decoration: BoxDecoration(color: badgeColor.withValues(alpha: 0.14), shape: BoxShape.circle),
                  child: Icon(badgeIcon, color: badgeColor, size: 30),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(l10n.adviceStatus, style: TextStyle(color: colors.secondaryText, fontSize: 13)),
                      Text(
                        statusText,
                        style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: badgeColor),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const Divider(height: 24),
            Text(l10n.reasons, style: TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: colors.primaryText)),
            const SizedBox(height: 8),
            ...reasons.map((r) => Padding(
                  padding: const EdgeInsets.symmetric(vertical: 4.0),
                  child: Row(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Icon(Icons.arrow_right, color: badgeColor, size: 20),
                      const SizedBox(width: 4),
                      Expanded(
                        child: Text(
                          r.toString(),
                          style: TextStyle(fontSize: 14, height: 1.35, color: colors.primaryText),
                        ),
                      ),
                    ],
                  ),
                )),
            const SizedBox(height: 12),
            DisclaimerBanner(text: disclaimer),
          ],
        ),
      ),
    );
  }
}

import 'package:flutter/material.dart';
import '../l10n/app_localizations.dart';
import 'package:fl_chart/fl_chart.dart';
import 'package:provider/provider.dart';
import '../core/api_client.dart';
import '../core/theme.dart';
import '../providers/locale_provider.dart';
import '../widgets/disclaimer_banner.dart';

class PriceScreen extends StatefulWidget {
  const PriceScreen({super.key});

  @override
  State<PriceScreen> createState() => _PriceScreenState();
}

class _PriceScreenState extends State<PriceScreen> {
  bool _isLoadingCommodities = true;
  bool _isLoadingPrediction = false;
  String? _errorMessage;

  List<dynamic> _commodities = [];
  List<dynamic> _markets = [];
  String _selectedCommodity = 'Onion';
  String? _selectedMarket;

  Map<String, dynamic>? _predictionData;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      _loadCommodities();
    });
  }

  Future<void> _loadCommodities() async {
    final lang = Provider.of<LocaleProvider>(context, listen: false).languageCode;
    setState(() => _isLoadingCommodities = true);

    try {
      final res = await ApiClient.get('/api/price/commodities', queryParams: {'lang': lang});
      if (res['success'] == true) {
        setState(() {
          _commodities = res['data']['commodities'] ?? [];
          _markets = res['data']['markets'] ?? [];
          if (_commodities.isNotEmpty) {
            _selectedCommodity = _commodities.first['key'];
          }
        });
        _fetchPricePrediction();
      }
    } catch (e) {
      setState(() => _errorMessage = e.toString());
    } finally {
      setState(() => _isLoadingCommodities = false);
    }
  }

  Future<void> _fetchPricePrediction() async {
    final lang = Provider.of<LocaleProvider>(context, listen: false).languageCode;
    setState(() {
      _isLoadingPrediction = true;
      _errorMessage = null;
    });

    try {
      final query = {
        'commodity': _selectedCommodity,
        'lang': lang,
      };
      if (_selectedMarket != null) {
        query['market'] = _selectedMarket!;
      }

      final res = await ApiClient.get('/api/price/predict', queryParams: query);
      if (res['success'] == true) {
        setState(() {
          _predictionData = res['data'];
        });
      } else {
        setState(() => _errorMessage = res['error'] ?? 'Prediction failed');
      }
    } catch (e) {
      setState(() => _errorMessage = e.toString());
    } finally {
      setState(() => _isLoadingPrediction = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;

    if (_isLoadingCommodities) {
      return Scaffold(
        appBar: AppBar(title: Text(l10n.priceTitle)),
        body: const Center(child: CircularProgressIndicator()),
      );
    }

    return Scaffold(
      appBar: AppBar(title: Text(l10n.priceTitle)),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(l10n.priceSubtitle, style: TextStyle(fontSize: 14, color: Colors.grey.shade700)),
            const SizedBox(height: 14),

            // Dropdown Selectors Card
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(l10n.selectCommodity, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
                    const SizedBox(height: 6),
                    DropdownButtonFormField<String>(
                      initialValue: _selectedCommodity,
                      decoration: const InputDecoration(contentPadding: EdgeInsets.symmetric(horizontal: 12, vertical: 8)),
                      items: _commodities.map<DropdownMenuItem<String>>((c) {
                        return DropdownMenuItem<String>(
                          value: c['key'],
                          child: Text(c['name'] ?? c['key']),
                        );
                      }).toList(),
                      onChanged: (val) {
                        if (val != null) {
                          setState(() => _selectedCommodity = val);
                          _fetchPricePrediction();
                        }
                      },
                    ),
                    const SizedBox(height: 12),
                    Text(l10n.selectMarket, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
                    const SizedBox(height: 6),
                    DropdownButtonFormField<String?>(
                      initialValue: _selectedMarket,
                      decoration: const InputDecoration(contentPadding: EdgeInsets.symmetric(horizontal: 12, vertical: 8)),
                      items: [
                        const DropdownMenuItem<String?>(
                          value: null,
                          child: Text('All Major Regional Mandis'),
                        ),
                        ..._markets.map<DropdownMenuItem<String?>>((m) {
                          return DropdownMenuItem<String?>(
                            value: m.toString(),
                            child: Text(m.toString()),
                          );
                        }),
                      ],
                      onChanged: (val) {
                        setState(() => _selectedMarket = val);
                        _fetchPricePrediction();
                      },
                    ),
                  ],
                ),
              ),
            ),

            if (_errorMessage != null) ...[
              const SizedBox(height: 12),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(color: Colors.red.shade50, borderRadius: BorderRadius.circular(10)),
                child: Text(_errorMessage!, style: TextStyle(color: Colors.red.shade900)),
              ),
            ],

            if (_isLoadingPrediction) ...[
              const SizedBox(height: 40),
              const Center(child: CircularProgressIndicator()),
            ] else if (_predictionData != null) ...[
              const SizedBox(height: 16),
              _buildTrendSummaryCard(_predictionData!, l10n),
              const SizedBox(height: 16),
              _buildChartCard(_predictionData!, l10n),
              const SizedBox(height: 12),
              DisclaimerBanner(text: _predictionData!['disclaimer'] ?? l10n.priceDisclaimer),
            ],

            const SizedBox(height: 24),
          ],
        ),
      ),
    );
  }

  Widget _buildTrendSummaryCard(Map<String, dynamic> data, AppLocalizations l10n) {
    final current = data['current_price'] ?? 0.0;
    final forecast7 = data['forecast_7_days'] ?? 0.0;
    final forecast30 = data['forecast_30_days'] ?? 0.0;
    final trendStr = data['trend'] ?? '';
    final trendEn = data['trend_en'] ?? 'Stable';
    final changePct = data['trend_change_pct'] ?? 0.0;

    Color trendColor;
    IconData trendIcon;
    if (trendEn == 'Rising') {
      trendColor = Colors.green.shade700;
      trendIcon = Icons.trending_up;
    } else if (trendEn == 'Falling') {
      trendColor = Colors.red.shade700;
      trendIcon = Icons.trending_down;
    } else {
      trendColor = Colors.blue.shade700;
      trendIcon = Icons.trending_flat;
    }

    return Card(
      elevation: 3,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(data['commodity'] ?? '', style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),
                    Text("${data['market'] ?? ''}, ${data['state'] ?? ''}", style: TextStyle(color: Colors.grey.shade600, fontSize: 13)),
                  ],
                ),
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                  decoration: BoxDecoration(
                    color: trendColor.withValues(alpha: 0.12),
                    borderRadius: BorderRadius.circular(20),
                    border: Border.all(color: trendColor),
                  ),
                  child: Row(
                    children: [
                      Icon(trendIcon, color: trendColor, size: 18),
                      const SizedBox(width: 4),
                      Text(
                        "$trendStr (${changePct >= 0 ? '+' : ''}$changePct%)",
                        style: TextStyle(color: trendColor, fontWeight: FontWeight.bold, fontSize: 12),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const Divider(height: 20),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceAround,
              children: [
                _buildPriceStat(l10n.currentPrice, "₹$current", Colors.black87),
                _buildPriceStat(l10n.forecast7Days, "₹$forecast7", trendColor),
                _buildPriceStat(l10n.forecast30Days, "₹$forecast30", Colors.blueGrey.shade800),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildPriceStat(String label, String value, Color color) {
    return Column(
      children: [
        Text(label, style: const TextStyle(fontSize: 12, color: Colors.black54)),
        const SizedBox(height: 4),
        Text(value, style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: color)),
        const Text("₹ / क्विंटल", style: TextStyle(fontSize: 10, color: Colors.grey)),
      ],
    );
  }

  Widget _buildChartCard(Map<String, dynamic> data, AppLocalizations l10n) {
    final List<dynamic> history = data['history'] ?? [];
    if (history.isEmpty) return const SizedBox.shrink();

    List<FlSpot> spots = [];
    double minPrice = double.infinity;
    double maxPrice = 0.0;

    for (int i = 0; i < history.length; i++) {
      final p = (history[i]['modal_price'] as num).toDouble();
      spots.add(FlSpot(i.toDouble(), p));
      if (p < minPrice) minPrice = p;
      if (p > maxPrice) maxPrice = p;
    }

    // Add forecast spot (7 days out)
    final pred7 = (data['forecast_7_days'] as num).toDouble();
    spots.add(FlSpot(history.length.toDouble() + 2, pred7));
    if (pred7 < minPrice) minPrice = pred7;
    if (pred7 > maxPrice) maxPrice = pred7;

    return Card(
      elevation: 2,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(l10n.pastPricesChart, style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold)),
            const SizedBox(height: 16),
            SizedBox(
              height: 200,
              child: LineChart(
                LineChartData(
                  gridData: const FlGridData(show: true, drawVerticalLine: false),
                  titlesData: const FlTitlesData(
                    rightTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
                    topTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
                  ),
                  borderData: FlBorderData(show: false),
                  minY: (minPrice * 0.9).floorToDouble(),
                  maxY: (maxPrice * 1.1).ceilToDouble(),
                  lineBarsData: [
                    LineChartBarData(
                      spots: spots,
                      isCurved: true,
                      color: AppTheme.primaryGreen,
                      barWidth: 3,
                      isStrokeCapRound: true,
                      dotData: const FlDotData(show: true),
                      belowBarData: BarAreaData(
                        show: true,
                        color: AppTheme.primaryGreen.withValues(alpha: 0.15),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

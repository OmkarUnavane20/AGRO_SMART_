import 'dart:io';
import 'package:flutter/material.dart';
import '../l10n/app_localizations.dart';
import 'package:image_picker/image_picker.dart';
import 'package:provider/provider.dart';
import '../core/api_client.dart';
import '../core/theme.dart';
import '../providers/locale_provider.dart';
import '../widgets/disclaimer_banner.dart';

class DiseaseScreen extends StatefulWidget {
  const DiseaseScreen({super.key});

  @override
  State<DiseaseScreen> createState() => _DiseaseScreenState();
}

class _DiseaseScreenState extends State<DiseaseScreen> {
  File? _selectedImage;
  bool _isLoading = false;
  String? _errorMessage;
  Map<String, dynamic>? _detectionResult;
  final ImagePicker _picker = ImagePicker();

  // Plant selection before upload (Requirement A)
  String _selectedPlant = 'auto';
  List<Map<String, String>> _plantOptions = const [
    {'id': 'auto', 'label': 'Not sure / Auto-detect'},
    {'id': 'Apple', 'label': 'Apple'},
    {'id': 'Blueberry', 'label': 'Blueberry'},
    {'id': 'Cherry', 'label': 'Cherry'},
    {'id': 'Corn', 'label': 'Corn (Maize)'},
    {'id': 'Grape', 'label': 'Grape'},
    {'id': 'Orange', 'label': 'Orange'},
    {'id': 'Peach', 'label': 'Peach'},
    {'id': 'Pepper,_bell', 'label': 'Bell Pepper (Capsicum)'},
    {'id': 'Potato', 'label': 'Potato'},
    {'id': 'Raspberry', 'label': 'Raspberry'},
    {'id': 'Soybean', 'label': 'Soybean'},
    {'id': 'Squash', 'label': 'Squash (Gourd)'},
    {'id': 'Strawberry', 'label': 'Strawberry'},
    {'id': 'Tomato', 'label': 'Tomato'},
  ];

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) => _loadPlantOptions());
  }

  Future<void> _loadPlantOptions() async {
    final lang = Provider.of<LocaleProvider>(context, listen: false).languageCode;
    try {
      final res = await ApiClient.get('/api/disease/plants', queryParams: {'lang': lang});
      if (res['success'] == true && res['data'] is List && mounted) {
        final loaded = (res['data'] as List)
            .whereType<Map>()
            .map((e) => {
                  'id': e['id']?.toString() ?? 'auto',
                  'label': e['label']?.toString() ?? '',
                })
            .where((e) => e['label']!.isNotEmpty)
            .toList();
        if (loaded.isNotEmpty) {
          setState(() {
            _plantOptions = loaded;
            if (!_plantOptions.any((p) => p['id'] == _selectedPlant)) {
              _selectedPlant = 'auto';
            }
          });
        }
      }
    } catch (_) {
      // Keep built-in default plant options when offline
    }
  }

  Future<void> _pickImage(ImageSource source) async {
    try {
      final pickedFile = await _picker.pickImage(
        source: source,
        maxWidth: 1280,
        maxHeight: 1280,
        imageQuality: 92, // Preserve fine lesion texture without heavy JPEG compression blur
      );
      if (pickedFile != null) {
        setState(() {
          _selectedImage = File(pickedFile.path);
          _errorMessage = null;
          _detectionResult = null;
        });
      }
    } catch (e) {
      setState(() {
        _errorMessage = 'Could not access image: $e';
      });
    }
  }

  Future<void> _analyzeImage() async {
    if (_selectedImage == null) return;
    final lang = Provider.of<LocaleProvider>(context, listen: false).languageCode;

    setState(() {
      _isLoading = true;
      _errorMessage = null;
      _detectionResult = null;
    });

    try {
      final res = await ApiClient.postMultipart(
        '/api/disease/detect',
        'image',
        _selectedImage!,
        fields: {
          'lang': lang,
          'plant': _selectedPlant,
        },
      );

      if (res['success'] == true) {
        setState(() {
          _detectionResult = res['data'];
        });
      } else {
        setState(() {
          _errorMessage = res['error'] ?? 'Detection failed';
        });
      }
    } catch (e) {
      setState(() {
        _errorMessage = e.toString();
      });
    } finally {
      setState(() {
        _isLoading = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;

    return Scaffold(
      appBar: AppBar(
        title: Text(l10n.diseaseTitle),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              l10n.diseaseSubtitle,
              style: TextStyle(fontSize: 14, color: Colors.grey.shade700),
            ),
            const SizedBox(height: 12),

            // Requirement G: Short photo guide tip before upload
            _buildPhotoGuideTip(),
            const SizedBox(height: 12),

            // Requirement A: Plant selection dropdown BEFORE upload
            DropdownButtonFormField<String>(
              initialValue: _selectedPlant,
              decoration: InputDecoration(
                labelText: '${l10n.selectCrop} (Optional)',
                prefixIcon: const Icon(Icons.eco_outlined, color: AppTheme.primaryGreen),
                border: OutlineInputBorder(borderRadius: BorderRadius.circular(12)),
                contentPadding: const EdgeInsets.symmetric(horizontal: 12, vertical: 12),
              ),
              isExpanded: true,
              items: _plantOptions
                  .map(
                    (plant) => DropdownMenuItem<String>(
                      value: plant['id'],
                      child: Text(plant['label'] ?? '', overflow: TextOverflow.ellipsis),
                    ),
                  )
                  .toList(),
              onChanged: _isLoading
                  ? null
                  : (val) {
                      if (val != null) {
                        setState(() {
                          _selectedPlant = val;
                        });
                      }
                    },
            ),
            const SizedBox(height: 14),

            // Image Preview or Placeholder Box
            Container(
              height: 230,
              decoration: BoxDecoration(
                color: AppTheme.colors(context).secondarySurface,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: AppTheme.colors(context).border, width: 2),
              ),
              child: _selectedImage != null
                  ? ClipRRect(
                      borderRadius: BorderRadius.circular(14),
                      child: Image.file(_selectedImage!, fit: BoxFit.cover, width: double.infinity),
                    )
                  : Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Icon(
                          Icons.add_a_photo_outlined,
                          size: 54,
                          color: AppTheme.colors(context).secondaryText.withValues(alpha: 0.7),
                        ),
                        const SizedBox(height: 8),
                        Text(
                          'No leaf image selected',
                          style: TextStyle(
                            color: AppTheme.colors(context).secondaryText,
                            fontSize: 14,
                          ),
                        ),
                      ],
                    ),
            ),

            const SizedBox(height: 14),

            // Pick Action Buttons
            Row(
              children: [
                Expanded(
                  child: OutlinedButton.icon(
                    onPressed: () => _pickImage(ImageSource.camera),
                    icon: const Icon(Icons.camera_alt),
                    label: Text(l10n.takePhoto, style: const TextStyle(fontSize: 14)),
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: OutlinedButton.icon(
                    onPressed: () => _pickImage(ImageSource.gallery),
                    icon: const Icon(Icons.photo_library),
                    label: Text(l10n.chooseGallery, style: const TextStyle(fontSize: 14)),
                  ),
                ),
              ],
            ),

            const SizedBox(height: 12),

            // Analyze Button
            ElevatedButton(
              onPressed: (_selectedImage == null || _isLoading) ? null : _analyzeImage,
              child: _isLoading
                  ? Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        const SizedBox(
                          height: 20,
                          width: 20,
                          child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2),
                        ),
                        const SizedBox(width: 12),
                        Text(l10n.analyzingLeaf),
                      ],
                    )
                  : Text(l10n.detectButton),
            ),

            // Error display (blurry / dark / overexposed / low leaf area)
            if (_errorMessage != null) ...[
              const SizedBox(height: 14),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: AppTheme.colors(context).errorBg,
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: AppTheme.colors(context).errorBorder),
                ),
                child: Row(
                  children: [
                    Icon(Icons.error_outline, color: AppTheme.colors(context).errorText),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        _errorMessage!,
                        style: TextStyle(
                          color: AppTheme.colors(context).errorText,
                          fontWeight: FontWeight.w500,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ],

            // Detection Result Section
            if (_detectionResult != null) ...[
              const SizedBox(height: 20),
              _buildDiagnosisCard(_detectionResult!, l10n),
            ],

            const SizedBox(height: 24),
          ],
        ),
      ),
    );
  }

  Widget _buildPhotoGuideTip() {
    final colors = AppTheme.colors(context);
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
      decoration: BoxDecoration(
        color: colors.softGreen,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: colors.primary.withValues(alpha: 0.35)),
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(Icons.tips_and_updates_outlined, color: colors.primary, size: 20),
          const SizedBox(width: 10),
          Expanded(
            child: Text(
              'Photo Tip: Capture one close-up leaf in bright natural light, hold steady in focus, and keep hands or shadows off the leaf.',
              style: TextStyle(fontSize: 12.5, color: colors.primaryText, height: 1.3),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildDiagnosisCard(Map<String, dynamic> data, AppLocalizations l10n) {
    final colors = AppTheme.colors(context);
    final bool uncertain = data['uncertain'] == true;
    final bool isHealthy = !uncertain && data['is_healthy'] == true;
    final String crop = data['crop'] ?? '';
    final String disease = data['disease_name'] ?? '';
    final double confidence = (data['confidence'] as num?)?.toDouble() ?? 0.0;
    final String? uncertaintyMessage = data['uncertainty_message'] as String?;
    final List<dynamic> topPredictions = data['top_predictions'] ?? [];
    final String symptoms = data['symptoms'] ?? '';
    final String causes = data['causes'] ?? '';
    final List<dynamic> prevention = data['prevention'] ?? [];
    final List<dynamic> management = data['management'] ?? [];
    final String disclaimer = data['disclaimer'] ?? '';

    final Color headerColor = uncertain
        ? colors.warningText
        : (isHealthy ? colors.primary : colors.errorText);
    final IconData headerIcon = uncertain
        ? Icons.help_outline_rounded
        : (isHealthy ? Icons.check_circle : Icons.warning_amber_rounded);

    return Card(
      elevation: 3,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            if (uncertain && uncertaintyMessage != null) ...[
              Container(
                padding: const EdgeInsets.all(12),
                margin: const EdgeInsets.only(bottom: 14),
                decoration: BoxDecoration(
                  color: colors.warningBg,
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: colors.warningBorder),
                ),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Icon(Icons.warning_amber_rounded, color: colors.warningText, size: 22),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        uncertaintyMessage,
                        style: TextStyle(
                          fontSize: 13,
                          fontWeight: FontWeight.w600,
                          color: colors.warningText,
                          height: 1.3,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ],

            Row(
              children: [
                Icon(headerIcon, color: headerColor, size: 28),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        uncertain ? 'Most Likely: $crop - $disease' : '$crop - $disease',
                        style: TextStyle(
                          fontSize: 18,
                          fontWeight: FontWeight.bold,
                          color: headerColor,
                        ),
                      ),
                      Text(
                        '${l10n.confidenceScore}: ${confidence.toStringAsFixed(1)}%',
                        style: TextStyle(
                          fontSize: 13,
                          color: colors.secondaryText,
                          fontWeight: FontWeight.w500,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),

            // Top 3 Possibilities Breakdown (Requirement E)
            if (topPredictions.isNotEmpty) ...[
              const Divider(height: 22),
              _buildSectionHeader('Top 3 Possibilities', Icons.analytics_outlined),
              const SizedBox(height: 8),
              ...topPredictions.take(3).map((item) {
                final m = item as Map<String, dynamic>;
                final label = '${m['crop'] ?? ''} - ${m['disease_name'] ?? ''}';
                final pct = (m['confidence'] as num?)?.toDouble() ?? 0.0;
                return Padding(
                  padding: const EdgeInsets.only(bottom: 8),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Expanded(
                            child: Text(
                              label,
                              style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w500),
                              overflow: TextOverflow.ellipsis,
                            ),
                          ),
                          Text(
                            '${pct.toStringAsFixed(1)}%',
                            style: const TextStyle(fontSize: 12.5, fontWeight: FontWeight.bold),
                          ),
                        ],
                      ),
                      const SizedBox(height: 3),
                      ClipRRect(
                        borderRadius: BorderRadius.circular(4),
                        child: LinearProgressIndicator(
                          value: (pct / 100.0).clamp(0.0, 1.0),
                          minHeight: 6,
                          backgroundColor: colors.secondarySurface,
                          color: colors.primary,
                        ),
                      ),
                    ],
                  ),
                );
              }),
            ],

            const Divider(height: 22),

            if (symptoms.isNotEmpty) ...[
              _buildSectionHeader(l10n.symptoms, Icons.visibility),
              const SizedBox(height: 4),
              Text(symptoms, style: const TextStyle(fontSize: 14, height: 1.4)),
              const SizedBox(height: 14),
            ],

            if (causes.isNotEmpty) ...[
              _buildSectionHeader(l10n.causes, Icons.bug_report),
              const SizedBox(height: 4),
              Text(causes, style: const TextStyle(fontSize: 14, height: 1.4)),
              const SizedBox(height: 14),
            ],

            if (prevention.isNotEmpty) ...[
              _buildSectionHeader(l10n.prevention, Icons.shield),
              const SizedBox(height: 4),
              ...prevention.map((p) => _buildBulletPoint(p.toString())),
              const SizedBox(height: 14),
            ],

            if (management.isNotEmpty) ...[
              _buildSectionHeader(l10n.management, Icons.healing),
              const SizedBox(height: 4),
              ...management.map((m) => _buildBulletPoint(m.toString())),
              const SizedBox(height: 14),
            ],

            DisclaimerBanner(text: disclaimer.isNotEmpty ? disclaimer : l10n.diseaseDisclaimer),
          ],
        ),
      ),
    );
  }

  Widget _buildSectionHeader(String title, IconData icon) {
    final colors = AppTheme.colors(context);
    return Row(
      children: [
        Icon(icon, size: 18, color: colors.primary),
        const SizedBox(width: 6),
        Text(
          title,
          style: TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: colors.primaryText),
        ),
      ],
    );
  }

  Widget _buildBulletPoint(String text) {
    final colors = AppTheme.colors(context);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 3.0),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text("• ", style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: colors.primary)),
          Expanded(
            child: Text(
              text,
              style: TextStyle(fontSize: 13.5, height: 1.35, color: colors.primaryText),
            ),
          ),
        ],
      ),
    );
  }
}

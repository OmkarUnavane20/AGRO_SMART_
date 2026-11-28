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

  Future<void> _pickImage(ImageSource source) async {
    try {
      final pickedFile = await _picker.pickImage(
        source: source,
        maxWidth: 1024,
        maxHeight: 1024,
        imageQuality: 85,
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
        fields: {'lang': lang},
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
            const SizedBox(height: 14),

            // Image Preview or Placeholder Box
            Container(
              height: 240,
              decoration: BoxDecoration(
                color: Colors.grey.shade100,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: Colors.grey.shade300, width: 2),
              ),
              child: _selectedImage != null
                  ? ClipRRect(
                      borderRadius: BorderRadius.circular(14),
                      child: Image.file(_selectedImage!, fit: BoxFit.cover, width: double.infinity),
                    )
                  : Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Icon(Icons.add_a_photo_outlined, size: 54, color: Colors.grey.shade400),
                        const SizedBox(height: 8),
                        Text(
                          'No leaf image selected',
                          style: TextStyle(color: Colors.grey.shade600, fontSize: 14),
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

            // Error display
            if (_errorMessage != null) ...[
              const SizedBox(height: 14),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: Colors.red.shade50,
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: Colors.red.shade200),
                ),
                child: Row(
                  children: [
                    const Icon(Icons.error_outline, color: Colors.red),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        _errorMessage!,
                        style: TextStyle(color: Colors.red.shade900, fontWeight: FontWeight.w500),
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

  Widget _buildDiagnosisCard(Map<String, dynamic> data, AppLocalizations l10n) {
    final bool isHealthy = data['is_healthy'] == true;
    final String crop = data['crop'] ?? '';
    final String disease = data['disease_name'] ?? '';
    final double confidence = (data['confidence'] as num?)?.toDouble() ?? 0.0;
    final String symptoms = data['symptoms'] ?? '';
    final String causes = data['causes'] ?? '';
    final List<dynamic> prevention = data['prevention'] ?? [];
    final List<dynamic> management = data['management'] ?? [];
    final String disclaimer = data['disclaimer'] ?? '';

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
                Icon(
                  isHealthy ? Icons.check_circle : Icons.warning_amber_rounded,
                  color: isHealthy ? AppTheme.primaryGreen : Colors.red,
                  size: 28,
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        "$crop - $disease",
                        style: TextStyle(
                          fontSize: 18,
                          fontWeight: FontWeight.bold,
                          color: isHealthy ? AppTheme.primaryGreen : Colors.red.shade900,
                        ),
                      ),
                      Text(
                        "${l10n.confidenceScore}: $confidence%",
                        style: TextStyle(fontSize: 13, color: Colors.grey.shade700, fontWeight: FontWeight.w500),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const Divider(height: 24),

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
    return Row(
      children: [
        Icon(icon, size: 18, color: AppTheme.primaryGreen),
        const SizedBox(width: 6),
        Text(
          title,
          style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.black87),
        ),
      ],
    );
  }

  Widget _buildBulletPoint(String text) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 3.0),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text("• ", style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: AppTheme.primaryGreen)),
          Expanded(child: Text(text, style: const TextStyle(fontSize: 13.5, height: 1.35))),
        ],
      ),
    );
  }
}

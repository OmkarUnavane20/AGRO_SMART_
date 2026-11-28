import 'package:flutter/material.dart';
import '../l10n/app_localizations.dart';
import 'package:provider/provider.dart';
import '../core/theme.dart';
import '../providers/locale_provider.dart';
import '../providers/server_provider.dart';

class SettingsScreen extends StatefulWidget {
  const SettingsScreen({super.key});

  @override
  State<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  late TextEditingController _urlController;

  @override
  void initState() {
    super.initState();
    final currentUrl = Provider.of<ServerProvider>(context, listen: false).baseUrl;
    _urlController = TextEditingController(text: currentUrl);
  }

  @override
  void dispose() {
    _urlController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;
    final localeProvider = Provider.of<LocaleProvider>(context);
    final serverProvider = Provider.of<ServerProvider>(context);

    return Scaffold(
      appBar: AppBar(
        title: Text(l10n.settingsTitle),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // 1. Language Selection Card
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        const Icon(Icons.language, color: AppTheme.primaryGreen),
                        const SizedBox(width: 8),
                        Text(l10n.selectLanguage, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
                      ],
                    ),
                    const Divider(height: 20),
                    RadioGroup<String>(
                      groupValue: localeProvider.languageCode,
                      onChanged: (val) {
                        if (val != null) localeProvider.setLocale(Locale(val));
                      },
                      child: Column(
                        children: [
                          RadioListTile<String>(
                            title: const Text('English (English)'),
                            value: 'en',
                            activeColor: AppTheme.primaryGreen,
                          ),
                          RadioListTile<String>(
                            title: const Text('मराठी (Marathi)'),
                            value: 'mr',
                            activeColor: AppTheme.primaryGreen,
                          ),
                          RadioListTile<String>(
                            title: const Text('हिन्दी (Hindi)'),
                            value: 'hi',
                            activeColor: AppTheme.primaryGreen,
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              ),
            ),

            const SizedBox(height: 14),

            // 2. Backend Server Configuration Card
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        const Icon(Icons.dns, color: AppTheme.primaryGreen),
                        const SizedBox(width: 8),
                        Text(l10n.serverConfig, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
                      ],
                    ),
                    const Divider(height: 20),
                    Text(l10n.serverUrl, style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w600)),
                    const SizedBox(height: 6),
                    TextField(
                      controller: _urlController,
                      decoration: InputDecoration(
                        hintText: l10n.serverHint,
                        suffixIcon: IconButton(
                          icon: const Icon(Icons.save, color: AppTheme.primaryGreen),
                          onPressed: () {
                            serverProvider.updateBaseUrl(_urlController.text);
                            ScaffoldMessenger.of(context).showSnackBar(
                              SnackBar(content: Text(l10n.save), backgroundColor: AppTheme.primaryGreen),
                            );
                          },
                        ),
                      ),
                    ),
                    const SizedBox(height: 10),
                    Wrap(
                      spacing: 8,
                      children: [
                        ActionChip(
                          label: const Text('Android Emulator (10.0.2.2)'),
                          onPressed: () {
                            _urlController.text = 'http://10.0.2.2:5000';
                            serverProvider.updateBaseUrl('http://10.0.2.2:5000');
                          },
                        ),
                        ActionChip(
                          label: const Text('Localhost (127.0.0.1)'),
                          onPressed: () {
                            _urlController.text = 'http://127.0.0.1:5000';
                            serverProvider.updateBaseUrl('http://127.0.0.1:5000');
                          },
                        ),
                      ],
                    ),
                    const SizedBox(height: 16),
                    OutlinedButton.icon(
                      onPressed: serverProvider.isConnecting ? null : () => serverProvider.testConnection(),
                      icon: serverProvider.isConnecting
                          ? const SizedBox(width: 16, height: 16, child: CircularProgressIndicator(strokeWidth: 2))
                          : const Icon(Icons.network_check),
                      label: Text(l10n.testConnection),
                    ),
                    if (serverProvider.lastCheckSuccess != null) ...[
                      const SizedBox(height: 10),
                      Container(
                        padding: const EdgeInsets.all(10),
                        decoration: BoxDecoration(
                          color: serverProvider.lastCheckSuccess! ? Colors.green.shade50 : Colors.red.shade50,
                          borderRadius: BorderRadius.circular(8),
                          border: Border.all(
                            color: serverProvider.lastCheckSuccess! ? Colors.green.shade300 : Colors.red.shade300,
                          ),
                        ),
                        child: Row(
                          children: [
                            Icon(
                              serverProvider.lastCheckSuccess! ? Icons.check_circle : Icons.error,
                              color: serverProvider.lastCheckSuccess! ? Colors.green.shade800 : Colors.red.shade800,
                            ),
                            const SizedBox(width: 8),
                            Expanded(
                              child: Text(
                                serverProvider.lastCheckSuccess! ? l10n.connectionSuccess : l10n.connectionFailed,
                                style: TextStyle(
                                  color: serverProvider.lastCheckSuccess! ? Colors.green.shade900 : Colors.red.shade900,
                                  fontWeight: FontWeight.w500,
                                  fontSize: 13,
                                ),
                              ),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ],
                ),
              ),
            ),

            const SizedBox(height: 14),

            // 3. About Section Card
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        const Icon(Icons.info, color: AppTheme.primaryGreen),
                        const SizedBox(width: 8),
                        Text(l10n.aboutApp, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
                      ],
                    ),
                    const Divider(height: 20),
                    Text(
                      l10n.aboutDescription,
                      style: TextStyle(fontSize: 13.5, color: Colors.grey.shade800, height: 1.4),
                    ),
                    const SizedBox(height: 12),
                    const Text(
                      'Version 1.0.0 (Production Ready)\nBuilt with Flutter (Dart) & Python Flask',
                      style: TextStyle(fontSize: 12, color: Colors.black54),
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 24),
          ],
        ),
      ),
    );
  }
}

import 'package:flutter/material.dart';
import '../l10n/app_localizations.dart';
import 'package:provider/provider.dart';
import '../core/api_client.dart';
import '../core/theme.dart';
import '../providers/locale_provider.dart';

class ChatMessage {
  final String text;
  final bool isUser;
  final DateTime time;

  ChatMessage({required this.text, required this.isUser, required this.time});
}

class ChatbotScreen extends StatefulWidget {
  const ChatbotScreen({super.key});

  @override
  State<ChatbotScreen> createState() => _ChatbotScreenState();
}

class _ChatbotScreenState extends State<ChatbotScreen> {
  final List<ChatMessage> _messages = [];
  final TextEditingController _textController = TextEditingController();
  final ScrollController _scrollController = ScrollController();
  bool _isSending = false;

  final Map<String, List<String>> _quickQuestions = {
    "en": [
      "How to control stem borers in maize?",
      "Best bio-fertilizer for wheat?",
      "How often should tomato be watered?",
      "What causes yellow leaf curl in vegetables?"
    ],
    "mr": [
      "मक्यावरील लष्करी अळी कशी रोखावी?",
      "गव्हासाठी सेंद्रिय खते कोणती द्यावीत?",
      "टोमॅटो पिकाला किती दिवसांनी पाणी द्यावे?",
      "पाने पिवळी पडण्याची मुख्य कारणे कोणती?"
    ],
    "hi": [
      "मक्के में तना छेदक कीट का नियंत्रण कैसे करें?",
      "गेहूं के लिए सबसे अच्छी जैविक खाद कौन सी है?",
      "टमाटर की फसल में कितने दिन पर सिंचाई करें?",
      "सब्जियों में पत्ती कुंचन रोग से कैसे बचें?"
    ]
  };

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      _addInitialGreeting();
    });
  }

  void _addInitialGreeting() {
    final lang = Provider.of<LocaleProvider>(context, listen: false).languageCode;
    String greeting;
    if (lang == 'mr') {
      greeting = "नमस्कार शेतकरी मित्र! मी आपला AI कृषी मित्र आहे. पिके, खते, कीड आणि रोग व्यवस्थापनाबद्दल आपले प्रश्न विचारा.";
    } else if (lang == 'hi') {
      greeting = "नमस्ते किसान भाई! मैं आपका AI कृषि मित्र हूँ। फसलों, खाद, कीट और रोग प्रबंधन पर अपना सवाल पूछें।";
    } else {
      greeting = "Hello Farmer Friend! I am your AI Agri Mitra. Ask me anything about crops, organic fertilizers, pest control, or weather management.";
    }
    setState(() {
      _messages.add(ChatMessage(text: greeting, isUser: false, time: DateTime.now()));
    });
  }

  Future<void> _sendMessage([String? quickText]) async {
    final text = quickText ?? _textController.text.trim();
    if (text.isEmpty || _isSending) return;

    final lang = Provider.of<LocaleProvider>(context, listen: false).languageCode;
    _textController.clear();

    setState(() {
      _messages.add(ChatMessage(text: text, isUser: true, time: DateTime.now()));
      _isSending = true;
    });
    _scrollToBottom();

    // Prepare recent history payload
    final historyPayload = _messages.take(_messages.length - 1).map((m) => {
      'role': m.isUser ? 'user' : 'model',
      'message': m.text
    }).toList();

    try {
      final res = await ApiClient.post('/api/chat', {
        'message': text,
        'lang': lang,
        'history': historyPayload,
      });

      if (res['success'] == true) {
        final reply = res['data']['reply'] ?? 'Thank you for your question.';
        setState(() {
          _messages.add(ChatMessage(text: reply, isUser: false, time: DateTime.now()));
        });
      } else {
        final err = res['error'] ?? 'Chatbot service error';
        setState(() {
          _messages.add(ChatMessage(text: "Notice: $err", isUser: false, time: DateTime.now()));
        });
      }
    } catch (e) {
      setState(() {
        _messages.add(ChatMessage(text: "Connection note: $e", isUser: false, time: DateTime.now()));
      });
    } finally {
      setState(() {
        _isSending = false;
      });
      _scrollToBottom();
    }
  }

  void _scrollToBottom() {
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (_scrollController.hasClients) {
        _scrollController.animateTo(
          _scrollController.position.maxScrollExtent,
          duration: const Duration(milliseconds: 300),
          curve: Curves.easeOut,
        );
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;
    final lang = Provider.of<LocaleProvider>(context).languageCode;
    final suggestions = _quickQuestions[lang] ?? _quickQuestions['en']!;

    final colors = AppTheme.colors(context);
    return Scaffold(
      appBar: AppBar(
        title: Text(l10n.chatTitle),
      ),
      body: Column(
        children: [
          // Quick Questions Chips
          Container(
            height: 48,
            color: colors.secondarySurface,
            child: ListView.builder(
              scrollDirection: Axis.horizontal,
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
              itemCount: suggestions.length,
              itemBuilder: (context, i) {
                return Padding(
                  padding: const EdgeInsets.only(right: 8.0),
                  child: ActionChip(
                    backgroundColor: colors.surface,
                    side: BorderSide(color: colors.primary),
                    label: Text(
                      suggestions[i],
                      style: TextStyle(fontSize: 12, color: colors.primary, fontWeight: FontWeight.w600),
                    ),
                    onPressed: () => _sendMessage(suggestions[i]),
                  ),
                );
              },
            ),
          ),

          // Message List
          Expanded(
            child: ListView.builder(
              controller: _scrollController,
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
              itemCount: _messages.length,
              itemBuilder: (context, i) {
                final msg = _messages[i];
                return _buildMessageBubble(msg);
              },
            ),
          ),

          if (_isSending)
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 16.0, vertical: 6.0),
              child: Row(
                children: [
                  SizedBox(
                    width: 16,
                    height: 16,
                    child: CircularProgressIndicator(strokeWidth: 2, color: colors.primary),
                  ),
                  const SizedBox(width: 8),
                  Text(
                    l10n.typingIndicator,
                    style: TextStyle(fontSize: 12, fontStyle: FontStyle.italic, color: colors.secondaryText),
                  ),
                ],
              ),
            ),

          // Disclaimer strip
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 4),
            color: colors.warningBg,
            child: Row(
              children: [
                Icon(Icons.info_outline, size: 14, color: colors.warningText),
                const SizedBox(width: 6),
                Expanded(
                  child: Text(
                    l10n.chatDisclaimer,
                    style: TextStyle(fontSize: 11, color: colors.warningText),
                  ),
                ),
              ],
            ),
          ),

          // Input Bar
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
            decoration: BoxDecoration(
              color: colors.surface,
              border: Border(top: BorderSide(color: colors.border)),
              boxShadow: [
                BoxShadow(color: Colors.black.withValues(alpha: 0.05), blurRadius: 4, offset: const Offset(0, -2)),
              ],
            ),
            child: SafeArea(
              child: Row(
                children: [
                  Expanded(
                    child: TextField(
                      controller: _textController,
                      style: TextStyle(color: colors.primaryText),
                      decoration: InputDecoration(
                        hintText: l10n.chatPlaceholder,
                        hintStyle: TextStyle(fontSize: 14, color: colors.secondaryText),
                        contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
                        filled: true,
                        fillColor: colors.secondarySurface,
                        border: OutlineInputBorder(borderRadius: BorderRadius.circular(24), borderSide: BorderSide.none),
                      ),
                      textInputAction: TextInputAction.send,
                      onSubmitted: (_) => _sendMessage(),
                    ),
                  ),
                  const SizedBox(width: 8),
                  CircleAvatar(
                    backgroundColor: AppTheme.primaryGreen,
                    radius: 24,
                    child: IconButton(
                      icon: const Icon(Icons.send, color: Colors.white, size: 20),
                      onPressed: _sendMessage,
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildMessageBubble(ChatMessage msg) {
    final colors = AppTheme.colors(context);
    return Align(
      alignment: msg.isUser ? Alignment.centerRight : Alignment.centerLeft,
      child: Container(
        margin: const EdgeInsets.symmetric(vertical: 4),
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
        constraints: BoxConstraints(maxWidth: MediaQuery.of(context).size.width * 0.82),
        decoration: BoxDecoration(
          color: msg.isUser ? AppTheme.primaryGreen : colors.surface,
          borderRadius: BorderRadius.only(
            topLeft: const Radius.circular(16),
            topRight: const Radius.circular(16),
            bottomLeft: Radius.circular(msg.isUser ? 16 : 4),
            bottomRight: Radius.circular(msg.isUser ? 4 : 16),
          ),
          border: msg.isUser ? null : Border.all(color: colors.border),
          boxShadow: [
            BoxShadow(color: Colors.black.withValues(alpha: 0.04), blurRadius: 4, offset: const Offset(0, 2)),
          ],
        ),
        child: Text(
          msg.text,
          style: TextStyle(
            fontSize: 14.5,
            height: 1.35,
            color: msg.isUser ? Colors.white : colors.primaryText,
          ),
        ),
      ),
    );
  }
}

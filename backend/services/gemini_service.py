"""
Gemini AI Agriculture Chatbot Service.
"""
from config import Config

OFFLINE_FALLBACKS = {
    "en": (
        "Hello! I am your AI Agriculture Assistant. Note: The Gemini API key is not currently configured "
        "in the backend .env file. For standard questions on crop nutrition, pest control, organic composting, "
        "or sowing times, please consult your nearest Krishi Vigyan Kendra (KVK) or enter your Gemini API key."
    ),
    "mr": (
        "नमस्कार शेतकरी बंधूंनो! मी आपला कृषी मित्र (AI Agriculture Assistant) आहे. "
        "सध्या बॅकएंड .env फाईलमध्ये Gemini API Key जोडलेली नाही. पिकांची खते, कीड नियंत्रण आणि लागवड तंत्रज्ञानासाठी "
        "आपल्या जवळच्या कृषी विज्ञान केंद्राशी (KVK) संपर्क साधा किंवा Gemini API Key कॉन्फिगर करा."
    ),
    "hi": (
        "नमस्ते किसान भाइयों! मैं आपका कृषि मित्र (AI Agriculture Assistant) हूँ। "
        "वर्तमान में बैकएंड .env फ़ाइल में Gemini API Key कॉन्फ़िगर नहीं की गई है। फसलों की खाद, कीट नियंत्रण और "
        "उचित बुवाई की जानकारी के लिए कृपया अपने नजदीकी कृषि विज्ञान केंद्र (KVK) से संपर्क करें या API Key जोड़ें।"
    )
}

SYSTEM_INSTRUCTION = """You are an intelligent, empathetic agriculture assistant for Indian farmers named "Smart Agri Mitra".
Follow these strict rules:
1. Answer in the requested language (English, Marathi मराठी, or Hindi हिन्दी).
2. Use simple, easily understandable words and short bullet points.
3. Give general agricultural information only (decision support). Never give definitive medical or heavy chemical prescriptions; always recommend consulting the local Krishi Vigyan Kendra (KVK) or agriculture extension officer.
4. If the question is NOT related to agriculture, farming, crops, weather, soil, or livestock, politely decline and redirect the user back to farming topics.
5. Emphasize organic solutions, integrated pest management (IPM), and water conservation whenever relevant.
"""

def generate_chat_reply(message, lang="en", history=None):
    api_key = Config.GEMINI_API_KEY
    if not api_key or api_key == "your_gemini_api_key_here":
        return OFFLINE_FALLBACKS.get(lang, OFFLINE_FALLBACKS["en"])
        
    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        
        # Configure model
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=SYSTEM_INSTRUCTION
        )
        
        # Build prompt with conversation history context
        prompt_parts = []
        if history and isinstance(history, list):
            # Keep last 6 exchanges
            for item in history[-6:]:
                role = item.get("role", "user")
                txt = item.get("message", item.get("text", ""))
                prompt_parts.append(f"{role.capitalize()}: {txt}")
                
        prompt_parts.append(f"Farmer's query in language '{lang}': {message}")
        prompt_text = "\n".join(prompt_parts)
        
        response = model.generate_content(
            prompt_text,
            generation_config={"temperature": 0.3, "max_output_tokens": 512}
        )
        return response.text
    except Exception as e:
        print(f"Gemini API request failed: {e}")
        # Return fallback with graceful message
        err_msg = OFFLINE_FALLBACKS.get(lang, OFFLINE_FALLBACKS["en"])
        return f"{err_msg}\n\n(Service notice: {str(e)[:120]})"

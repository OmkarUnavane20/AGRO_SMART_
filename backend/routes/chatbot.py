from flask import Blueprint, request, jsonify
from services.gemini_service import generate_chat_reply
from database import db, ChatHistory

chatbot_bp = Blueprint("chatbot", __name__, url_prefix="/api/chat")

@chatbot_bp.route("", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    lang = request.args.get("lang") or data.get("lang", "en")
    if lang not in ["en", "mr", "hi"]:
        lang = "en"
        
    history = data.get("history", [])
    device_id = data.get("device_id")
    
    if not message:
        return jsonify({"success": False, "data": None, "error": "Message content cannot be empty."}), 400
        
    reply = generate_chat_reply(message, lang, history)
    
    # Save to ChatHistory
    try:
        user_msg = ChatHistory(device_id=device_id, role="user", message=message, lang=lang)
        model_msg = ChatHistory(device_id=device_id, role="model", message=reply, lang=lang)
        db.session.add(user_msg)
        db.session.add(model_msg)
        db.session.commit()
    except Exception as db_err:
        db.session.rollback()
        print(f"Chat save note: {db_err}")
        
    return jsonify({
        "success": True,
        "data": {
            "reply": reply,
            "lang": lang
        },
        "error": None
    })

@chatbot_bp.route("/history", methods=["GET"])
def get_chat_history():
    device_id = request.args.get("device_id")
    limit = int(request.args.get("limit", 20))
    query = ChatHistory.query
    if device_id:
        query = query.filter_by(device_id=device_id)
        
    records = query.order_by(ChatHistory.timestamp.asc()).limit(limit).all()
    return jsonify({
        "success": True,
        "data": [r.to_dict() for r in records],
        "error": None
    })

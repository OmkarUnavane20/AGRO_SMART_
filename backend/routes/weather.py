from flask import Blueprint, request, jsonify
from services.weather_service import fetch_weather_from_api

weather_bp = Blueprint("weather", __name__, url_prefix="/api/weather")

@weather_bp.route("", methods=["GET"])
def get_weather():
    try:
        lat = float(request.args.get("lat", 19.9975))  # Default to Maharashtra Nashik / Agri Hub
        lon = float(request.args.get("lon", 73.7898))
    except ValueError:
        return jsonify({"success": False, "data": None, "error": "Invalid latitude or longitude."}), 400
        
    lang = request.args.get("lang", "en")
    if lang not in ["en", "mr", "hi"]:
        lang = "en"
        
    data = fetch_weather_from_api(lat, lon, lang)
    return jsonify({
        "success": True,
        "data": data,
        "error": None
    })

import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "ml" / "models"
UPLOAD_DIR = BASE_DIR / "uploads"

# Ensure runtime directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Load environment from .env file
load_dotenv(BASE_DIR / ".env")

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    AUTH_TOKEN_SECRET = os.getenv("AUTH_TOKEN_SECRET") or os.getenv("SECRET_KEY")
    AUTH_TOKEN_TTL_SECONDS = int(os.getenv("AUTH_TOKEN_TTL_SECONDS", 60 * 60 * 24))
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    DEBUG = FLASK_ENV == "development"
    PORT = int(os.getenv("PORT", 5000))
    
    # SQLAlchemy
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'smart_agri.db'}")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # External APIs
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
    DATA_GOV_API_KEY = os.getenv("DATA_GOV_API_KEY", "")
    
    # Upload limits
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
    
    # Cache duration in seconds (10 minutes for weather)
    WEATHER_CACHE_DURATION = 600

    # Firebase Admin SDK configuration
    FIREBASE_CREDENTIALS_PATH = os.getenv("FIREBASE_CREDENTIALS_PATH", str(BASE_DIR / "serviceAccountKey.json"))
    FIREBASE_SERVICE_ACCOUNT_JSON = os.getenv("FIREBASE_SERVICE_ACCOUNT_JSON", "")
    FIREBASE_PROJECT_ID = os.getenv("FIREBASE_PROJECT_ID", "")

    # Plant Disease Detection Configuration & Quality Gate Thresholds
    DISEASE_CLASSES_PATH = os.getenv("DISEASE_CLASSES_PATH", str(MODELS_DIR / "classes.json"))
    DISEASE_FINETUNED_MODEL_PATH = os.getenv(
        "DISEASE_FINETUNED_MODEL_PATH", str(MODELS_DIR / "plant_disease_finetuned.pt")
    )
    DISEASE_BASE_MODEL_PATH = os.getenv(
        "DISEASE_BASE_MODEL_PATH", str(MODELS_DIR / "plant_disease_model_1_latest.pt")
    )
    DISEASE_HF_REPO_ID = os.getenv("DISEASE_HF_REPO_ID", "gopalkumr/Plant-disease-detection")
    DISEASE_AUTO_DOWNLOAD = os.getenv("DISEASE_AUTO_DOWNLOAD", "true").lower() == "true"
    DISEASE_NORMALIZE_MODE = os.getenv("DISEASE_NORMALIZE_MODE", "zero_one")  # 'zero_one' or 'imagenet'

    # Tuned Image Quality Gate Thresholds
    DISEASE_MIN_RESOLUTION = int(os.getenv("DISEASE_MIN_RESOLUTION", 128))
    DISEASE_MIN_BLUR_VARIANCE = float(os.getenv("DISEASE_MIN_BLUR_VARIANCE", 50.0))
    DISEASE_MIN_BRIGHTNESS = float(os.getenv("DISEASE_MIN_BRIGHTNESS", 35.0))
    DISEASE_MAX_BRIGHTNESS = float(os.getenv("DISEASE_MAX_BRIGHTNESS", 225.0))
    DISEASE_MIN_LEAF_RATIO = float(os.getenv("DISEASE_MIN_LEAF_RATIO", 0.08))
    DISEASE_BG_SOFT_THRESHOLD = float(os.getenv("DISEASE_BG_SOFT_THRESHOLD", 0.65))
    DISEASE_CONFIDENCE_THRESHOLD = float(os.getenv("DISEASE_CONFIDENCE_THRESHOLD", 0.60))
    DISEASE_HEALTHY_MARGIN_THRESHOLD = float(os.getenv("DISEASE_HEALTHY_MARGIN_THRESHOLD", 0.15))

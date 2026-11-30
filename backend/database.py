from datetime import datetime, timezone
import json
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.String(100), primary_key=True)
    # Nullable for compatibility with records created by older device-only builds.
    full_name = db.Column(db.String(120), nullable=True)
    email = db.Column(db.String(254), nullable=True)
    mobile_number = db.Column(db.String(20), nullable=True)
    password_hash = db.Column(db.String(255), nullable=True)
    preferred_language = db.Column(db.String(10), default="en", nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "mobile_number": self.mobile_number,
            "preferred_language": self.preferred_language,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

class DiseaseHistory(db.Model):
    __tablename__ = "disease_history"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    device_id = db.Column(db.String(100), nullable=True, index=True)
    image_filename = db.Column(db.String(255), nullable=True)
    predicted_class = db.Column(db.String(100), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    disease_name_en = db.Column(db.String(100), nullable=False)
    disease_name_localized = db.Column(db.String(100), nullable=True)
    is_healthy = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id": self.id,
            "device_id": self.device_id,
            "image_filename": self.image_filename,
            "predicted_class": self.predicted_class,
            "confidence": self.confidence,
            "disease_name_en": self.disease_name_en,
            "disease_name_localized": self.disease_name_localized,
            "is_healthy": self.is_healthy,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

class CropHistory(db.Model):
    __tablename__ = "crop_history"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    device_id = db.Column(db.String(100), nullable=True, index=True)
    n = db.Column(db.Float, nullable=False)
    p = db.Column(db.Float, nullable=False)
    k = db.Column(db.Float, nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    ph = db.Column(db.Float, nullable=False)
    rainfall = db.Column(db.Float, nullable=False)
    top_crops_json = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id": self.id,
            "device_id": self.device_id,
            "n": self.n,
            "p": self.p,
            "k": self.k,
            "temperature": self.temperature,
            "humidity": self.humidity,
            "ph": self.ph,
            "rainfall": self.rainfall,
            "top_crops": json.loads(self.top_crops_json) if self.top_crops_json else [],
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

class ChatHistory(db.Model):
    __tablename__ = "chat_history"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    device_id = db.Column(db.String(100), nullable=True, index=True)
    role = db.Column(db.String(20), nullable=False)  # 'user' or 'model'
    message = db.Column(db.Text, nullable=False)
    lang = db.Column(db.String(10), default="en")
    timestamp = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id": self.id,
            "device_id": self.device_id,
            "role": self.role,
            "message": self.message,
            "lang": self.lang,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
        }

class WeatherCache(db.Model):
    __tablename__ = "weather_cache"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    cache_key = db.Column(db.String(100), unique=True, nullable=False, index=True)
    lat = db.Column(db.Float, nullable=False)
    lon = db.Column(db.Float, nullable=False)
    weather_data_json = db.Column(db.Text, nullable=False)
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "cache_key": self.cache_key,
            "lat": self.lat,
            "lon": self.lon,
            "data": json.loads(self.weather_data_json) if self.weather_data_json else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

def init_db(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()
        # create_all does not add columns to an existing SQLite table. Keep existing
        # device records and migrate the current users table in place.
        if db.engine.dialect.name == "sqlite":
            from sqlalchemy import inspect, text

            columns = {column["name"] for column in inspect(db.engine).get_columns("users")}
            additions = {
                "full_name": "VARCHAR(120)",
                "email": "VARCHAR(254)",
                "mobile_number": "VARCHAR(20)",
                "password_hash": "VARCHAR(255)",
            }
            with db.engine.begin() as connection:
                for name, column_type in additions.items():
                    if name not in columns:
                        connection.execute(text(f"ALTER TABLE users ADD COLUMN {name} {column_type}"))
                connection.execute(
                    text("CREATE UNIQUE INDEX IF NOT EXISTS uq_users_email ON users (email)")
                )

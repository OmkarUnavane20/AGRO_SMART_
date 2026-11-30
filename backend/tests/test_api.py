import io
import sys
from pathlib import Path
import pytest
import numpy as np
import cv2
import jwt
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from app import create_app
from database import User, db

@pytest.fixture
def client():
    secret = "test-only-secret-for-api-suite"
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "AUTH_TOKEN_SECRET": secret,
    })
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            user = User(id="api-test-user", full_name="API Test", email="api-test@example.test", password_hash="test-hash")
            db.session.add(user)
            db.session.commit()
            now = int(datetime.now(timezone.utc).timestamp())
            token = jwt.encode({"sub": user.id, "iat": now, "exp": now + 3600}, secret, algorithm="HS256")
        client.environ_base["HTTP_AUTHORIZATION"] = f"Bearer {token}"
        yield client

def test_health_check(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert data["modules"]["crop_recommendation"] is True
    assert data["modules"]["plant_disease_detection"] is True

def test_crop_recommendation_valid(client):
    payload = {
        "N": 80,
        "P": 45,
        "K": 40,
        "temperature": 25.5,
        "humidity": 80.0,
        "ph": 6.5,
        "rainfall": 200.0,
        "lang": "en"
    }
    res = client.post("/api/crop/recommend", json=payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert len(data["data"]["top_crops"]) == 3
    assert "disclaimer" in data["data"]

def test_crop_recommendation_invalid(client):
    payload = {
        "N": 9999,  # Out of range
        "P": 45,
        "K": 40
    }
    res = client.post("/api/crop/recommend", json=payload)
    assert res.status_code == 400
    data = res.get_json()
    assert data["success"] is False

def test_crop_list(client):
    res = client.get("/api/crop/crops?lang=mr")
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert len(data["data"]) == 22

def test_disease_classes(client):
    res = client.get("/api/disease/classes?lang=hi")
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert len(data["data"]) == 38

def test_disease_detection_with_leaf(client):
    # Create green leaf-like synthetic test image (224x224 green rectangle)
    img = np.zeros((224, 224, 3), dtype=np.uint8)
    img[:, :] = [35, 150, 45]  # Green BGR
    is_success, buffer = cv2.imencode(".jpg", img)
    io_buf = io.BytesIO(buffer)
    
    res = client.post(
        "/api/disease/detect",
        data={"image": (io_buf, "test_leaf.jpg"), "lang": "en"},
        content_type="multipart/form-data"
    )
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert "class_name" in data["data"]
    assert "symptoms" in data["data"]
    assert "disclaimer" in data["data"]

def test_disease_detection_non_leaf(client):
    # Pure black image (no green pixels)
    img = np.zeros((224, 224, 3), dtype=np.uint8)
    is_success, buffer = cv2.imencode(".jpg", img)
    io_buf = io.BytesIO(buffer)
    
    res = client.post(
        "/api/disease/detect",
        data={"image": (io_buf, "not_leaf.jpg"), "lang": "en"},
        content_type="multipart/form-data"
    )
    assert res.status_code == 422
    data = res.get_json()
    assert data["success"] is False
    assert "No plant leaf detected" in data["error"]

def test_weather_endpoint(client):
    res = client.get("/api/weather?lat=19.99&lon=73.78&lang=mr")
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert "temp" in data["data"]
    assert len(data["data"]["forecast"]) > 0

def test_irrigation_suggest(client):
    payload = {
        "crop": "tomato",
        "soil_moisture": 30.0,  # Below min (45%) -> should say irrigate now
        "lang": "en"
    }
    res = client.post("/api/irrigation/suggest", json=payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert data["data"]["status_code"] in ["irrigate_now", "irrigate_later", "no_irrigation"]
    assert len(data["data"]["reasons"]) > 0
    assert "disclaimer" in data["data"]

def test_price_commodities(client):
    res = client.get("/api/price/commodities?lang=hi")
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert len(data["data"]["commodities"]) > 0

def test_price_predict(client):
    res = client.get("/api/price/predict?commodity=Onion&lang=en")
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert "forecast_7_days" in data["data"]
    assert "trend" in data["data"]
    assert len(data["data"]["history"]) > 0

def test_chatbot(client):
    payload = {
        "message": "How much water does wheat need in winter?",
        "lang": "en"
    }
    res = client.post("/api/chat", json=payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert len(data["data"]["reply"]) > 0

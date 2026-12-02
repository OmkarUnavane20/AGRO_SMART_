import sqlite3
import sys
from pathlib import Path

import pytest

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from app import create_app
from database import User, db
from services.firebase_service import _mock_users_store


@pytest.fixture
def auth_app():
    _mock_users_store.clear()
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    yield app
    with app.app_context():
        db.session.remove()


def test_register_profile_and_duplicate_uid(auth_app):
    with auth_app.test_client() as client:
        headers = {"Authorization": "Bearer mock_token_firebase_uid_001"}
        registration = client.post(
            "/api/auth/register",
            json={
                "name": "Test Farmer",
                "email": "Farmer@example.test",
                "mobile": "+911234567890",
                "village": "Niphad",
                "district": "Nashik",
                "state": "Maharashtra",
                "role": "admin",  # Attempted role escalation must be ignored
            },
            headers=headers,
        )
        assert registration.status_code == 201
        user_data = registration.get_json()["data"]["user"]
        assert user_data["email"] == "farmer@example.test"
        assert user_data["role"] == "farmer"
        assert user_data["status"] == "active"

        duplicate = client.post(
            "/api/auth/register",
            json={
                "name": "Another Name",
                "email": "farmer@example.test",
                "mobile": "9876543210",
            },
            headers=headers,
        )
        assert duplicate.status_code == 409

        profile = client.get("/api/auth/profile", headers=headers)
        assert profile.status_code == 200
        assert profile.get_json()["data"]["user"]["email"] == "farmer@example.test"


def test_auth_validation_and_protected_routes(auth_app):
    with auth_app.test_client() as client:
        # Missing bearer token
        unauth_reg = client.post("/api/auth/register", json={
            "name": "Farmer",
            "email": "farmer@example.test",
            "mobile": "9876543210",
        })
        assert unauth_reg.status_code == 401

        # Invalid payload with valid Firebase token
        invalid_reg = client.post(
            "/api/auth/register",
            json={
                "name": "F",
                "email": "not-an-email",
                "mobile": "123",
            },
            headers={"Authorization": "Bearer mock_token_invalid_check"},
        )
        assert invalid_reg.status_code == 400

        # Protected ML routes must reject unauthenticated calls
        assert client.get("/api/crop/crops").status_code == 401
        assert client.get("/api/auth/profile").status_code == 401
        assert client.get("/api/auth/profile", headers={"Authorization": "Bearer invalid.jwt.token"}).status_code == 401


def test_schema_migration_preserves_existing_users(tmp_path):
    database_path = tmp_path / "existing.sqlite"
    connection = sqlite3.connect(database_path)
    connection.execute(
        "CREATE TABLE users (id VARCHAR(100) PRIMARY KEY, preferred_language VARCHAR(10) NOT NULL, created_at DATETIME)"
    )
    connection.execute(
        "INSERT INTO users (id, preferred_language, created_at) VALUES (?, ?, ?)",
        ("legacy-device", "mr", "2024-01-01 00:00:00"),
    )
    connection.commit()
    connection.close()

    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{database_path.as_posix()}",
    })
    with app.app_context():
        legacy_user = db.session.get(User, "legacy-device")
        assert legacy_user is not None
        assert legacy_user.preferred_language == "mr"
        assert legacy_user.email is None
        assert legacy_user.password_hash is None
        db.session.remove()
        db.engine.dispose()

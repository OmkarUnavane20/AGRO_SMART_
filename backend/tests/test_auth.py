import sys
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

import jwt
import pytest
from werkzeug.security import check_password_hash

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from app import create_app
from database import User, db

TEST_SECRET = "test-only-auth-secret"


@pytest.fixture
def auth_app():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "AUTH_TOKEN_SECRET": TEST_SECRET,
    })
    yield app
    with app.app_context():
        db.session.remove()


def test_register_login_me_and_duplicate_email(auth_app):
    with auth_app.test_client() as client:
        registration = client.post("/api/auth/register", json={
            "full_name": "Test Farmer",
            "email": "Farmer@example.test",
            "mobile_number": "+911234567890",
            "password": "Farm2026Pass",
        })
        assert registration.status_code == 201
        with auth_app.app_context():
            account = User.query.filter_by(email="farmer@example.test").first()
            assert account is not None
            assert account.password_hash != "Farm2026Pass"
            assert check_password_hash(account.password_hash, "Farm2026Pass")
        assert "password_hash" not in registration.get_json()["data"]["user"]

        duplicate = client.post("/api/auth/register", json={
            "full_name": "Another Name",
            "email": "farmer@example.test",
            "password": "Farm2026Pass",
        })
        assert duplicate.status_code == 409

        bad_login = client.post("/api/auth/login", json={
            "email": "farmer@example.test",
            "password": "WrongPass123",
        })
        assert bad_login.status_code == 401

        login = client.post("/api/auth/login", json={
            "email": "farmer@example.test",
            "password": "Farm2026Pass",
        })
        assert login.status_code == 200
        token = login.get_json()["data"]["token"]
        profile = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert profile.status_code == 200
        assert profile.get_json()["data"]["user"]["email"] == "farmer@example.test"


def test_auth_validation_and_protected_routes(auth_app):
    with auth_app.test_client() as client:
        invalid_registration = client.post("/api/auth/register", json={
            "full_name": "Farmer",
            "email": "not-an-email",
            "password": "weak",
        })
        assert invalid_registration.status_code == 400
        assert client.get("/api/crop/crops").status_code == 401

        now = int(datetime.now(timezone.utc).timestamp())
        expired = jwt.encode({"sub": "missing", "iat": now - 60, "exp": now - 1}, TEST_SECRET, algorithm="HS256")
        response = client.get("/api/auth/me", headers={"Authorization": f"Bearer {expired}"})
        assert response.status_code == 401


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
        "AUTH_TOKEN_SECRET": TEST_SECRET,
    })
    with app.app_context():
        legacy_user = db.session.get(User, "legacy-device")
        assert legacy_user is not None
        assert legacy_user.preferred_language == "mr"
        assert legacy_user.email is None
        assert legacy_user.password_hash is None
        db.session.remove()
        db.engine.dispose()

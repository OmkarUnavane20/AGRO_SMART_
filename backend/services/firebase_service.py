import json
import logging
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import firebase_admin
from firebase_admin import auth, credentials, firestore

from config import Config

logger = logging.getLogger(__name__)

_firebase_app = None
_firestore_db = None
_is_mock_mode = False

# In-memory mock store for local testing/fallback when serviceAccountKey is not yet configured
_mock_users_store: Dict[str, Dict[str, Any]] = {}


def init_firebase():
    """
    Initializes the Firebase Admin SDK and Firestore client.
    Supports:
    1. Direct JSON string via FIREBASE_SERVICE_ACCOUNT_JSON (ideal for Render/cloud env vars)
    2. File path via FIREBASE_CREDENTIALS_PATH (local development)
    3. Google Application Default Credentials
    4. Development fallback mode if credentials are not yet added
    """
    global _firebase_app, _firestore_db, _is_mock_mode

    if _firebase_app is not None:
        return _firebase_app, _firestore_db

    try:
        # Check if already initialized by another module
        _firebase_app = firebase_admin.get_app()
        _firestore_db = firestore.client()
        logger.info("Firebase Admin SDK already initialized.")
        return _firebase_app, _firestore_db
    except ValueError:
        pass

    cred = None

    # Option 1: Direct JSON string from environment variable
    json_str = Config.FIREBASE_SERVICE_ACCOUNT_JSON.strip()
    if json_str:
        try:
            cert_dict = json.loads(json_str)
            cred = credentials.Certificate(cert_dict)
            logger.info("Loaded Firebase credentials from FIREBASE_SERVICE_ACCOUNT_JSON.")
        except Exception as e:
            logger.error(f"Failed to parse FIREBASE_SERVICE_ACCOUNT_JSON: {e}")

    # Option 2: File path
    if cred is None:
        key_path = Path(Config.FIREBASE_CREDENTIALS_PATH)
        if key_path.is_file():
            try:
                cred = credentials.Certificate(str(key_path))
                logger.info(f"Loaded Firebase credentials from file: {key_path}")
            except Exception as e:
                logger.error(f"Failed to load certificate from {key_path}: {e}")

    # Option 3: Standard Google Cloud Application Default Credentials
    if cred is None and os.getenv("GOOGLE_APPLICATION_CREDENTIALS"):
        try:
            cred = credentials.ApplicationDefault()
            logger.info("Using Google Application Default Credentials for Firebase.")
        except Exception as e:
            logger.warning(f"Failed to load ADC: {e}")

    if cred is not None:
        try:
            options = {}
            if Config.FIREBASE_PROJECT_ID:
                options["projectId"] = Config.FIREBASE_PROJECT_ID
            _firebase_app = firebase_admin.initialize_app(cred, options)
            _firestore_db = firestore.client()
            _is_mock_mode = False
            logger.info("Firebase Admin SDK & Firestore successfully connected!")
            return _firebase_app, _firestore_db
        except Exception as e:
            logger.error(f"Firebase initialization failed: {e}")

    # Option 4: Local development fallback mode
    logger.warning(
        "Notice: Firebase service account credentials not found. Running in Development Mock Mode.\n"
        "Place your 'serviceAccountKey.json' in 'backend/' or set FIREBASE_SERVICE_ACCOUNT_JSON in .env "
        "for live Firebase authentication."
    )
    _is_mock_mode = True
    return None, None


def is_mock_mode() -> bool:
    """Returns True if running in local development fallback mode without real service account."""
    if _firebase_app is None and not _is_mock_mode:
        init_firebase()
    return _is_mock_mode


def get_firestore_client():
    """Returns the Firestore client, initializing if needed."""
    global _firestore_db
    if _firestore_db is None and not _is_mock_mode:
        _, _firestore_db = init_firebase()
    return _firestore_db


def verify_id_token(id_token: str) -> Dict[str, Any]:
    """
    Verifies a Firebase ID token sent from the Flutter client.
    Returns the decoded token claims dictionary.
    Raises ValueError / auth.InvalidIdTokenError on failure.
    """
    if is_mock_mode():
        # Development fallback: support test tokens
        if id_token.startswith("mock_token_"):
            uid = id_token.replace("mock_token_", "")
            user = _mock_users_store.get(uid, {"uid": uid, "role": "farmer", "status": "active"})
            return {
                "uid": uid,
                "email": user.get("email", f"{uid}@example.com"),
                "admin": user.get("role") == "admin",
                "role": user.get("role", "farmer"),
            }
        # If a real JWT was passed during mock mode, attempt basic inspection or require real credentials
        logger.warning("verify_id_token called in mock mode. Add serviceAccountKey.json for full verification.")
        # For mock demo testing:
        return {"uid": "mock_demo_user", "email": "farmer@example.com", "role": "farmer", "admin": False}

    return auth.verify_id_token(id_token)


def get_user_profile(uid: str) -> Optional[Dict[str, Any]]:
    """
    Retrieves a user profile from Cloud Firestore: users/{uid}
    """
    if is_mock_mode():
        return _mock_users_store.get(uid)

    db = get_firestore_client()
    if db is None:
        return None

    doc_ref = db.collection("users").document(uid)
    doc = doc_ref.get()
    if doc.exists:
        data = doc.to_dict() or {}
        # Convert Firestore timestamps to ISO strings for JSON serialization
        created_at = data.get("createdAt")
        if created_at and hasattr(created_at, "isoformat"):
            data["createdAt"] = created_at.isoformat()
        elif created_at and hasattr(created_at, "timestamp"):
            from datetime import datetime, timezone
            data["createdAt"] = datetime.fromtimestamp(created_at.timestamp(), tz=timezone.utc).isoformat()
        return data
    return None


def create_farmer_profile(
    uid: str,
    email: str,
    name: str,
    mobile: str,
    village: Optional[str] = None,
    district: Optional[str] = None,
    state: Optional[str] = "Maharashtra",
) -> Dict[str, Any]:
    """
    Creates a new farmer profile in Firestore under users/{uid}.
    CRITICAL: The backend assigns role='farmer' and status='active'.
    User roles supplied by frontend are never trusted.
    """
    profile = {
        "uid": uid,
        "name": name.strip(),
        "email": email.strip().lower(),
        "mobile": mobile.strip(),
        "role": "farmer",
        "status": "active",
        "village": (village or "").strip(),
        "district": (district or "").strip(),
        "state": (state or "Maharashtra").strip(),
        "createdAt": firestore.SERVER_TIMESTAMP if not is_mock_mode() else "2026-11-30T19:00:00Z",
    }

    if is_mock_mode():
        _mock_users_store[uid] = dict(profile)
        return _mock_users_store[uid]

    db = get_firestore_client()
    if db is not None:
        db.collection("users").document(uid).set(profile)
        # Fetch fresh doc
        return get_user_profile(uid) or profile
    return profile


def create_admin_user(
    email: str,
    password: str,
    name: str = "AgroSmart Administrator",
) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
    """
    Server-side administrative account creation.
    1. Creates/retrieves user in Firebase Auth.
    2. Sets Firebase custom claims: {"admin": True, "role": "admin"}.
    3. Saves admin profile in Cloud Firestore: users/{uid}.
    """
    if is_mock_mode():
        uid = f"admin_{email.split('@')[0]}"
        profile = {
            "uid": uid,
            "email": email.lower(),
            "name": name,
            "role": "admin",
            "status": "active",
            "createdAt": "2026-11-30T19:00:00Z",
        }
        _mock_users_store[uid] = profile
        return True, uid, profile

    try:
        # Check if already exists in Firebase Auth
        try:
            user = auth.get_user_by_email(email)
            uid = user.uid
            # Update password
            auth.update_user(uid, password=password, display_name=name)
        except auth.UserNotFoundError:
            # Create new Firebase Auth user
            user = auth.create_user(
                email=email,
                password=password,
                display_name=name,
            )
            uid = user.uid

        # Set custom claims on Firebase Auth user
        auth.set_custom_user_claims(uid, {"admin": True, "role": "admin"})
        logger.info(f"Custom claims 'admin=True' set for UID: {uid}")

        # Store profile in Firestore
        profile = {
            "uid": uid,
            "email": email.lower(),
            "name": name,
            "role": "admin",
            "status": "active",
            "createdAt": firestore.SERVER_TIMESTAMP,
        }
        db = get_firestore_client()
        if db is not None:
            db.collection("users").document(uid).set(profile, merge=True)

        return True, uid, profile
    except Exception as e:
        logger.exception("Failed to create admin user")
        return False, str(e), None


def update_farmer_status(uid: str, new_status: str) -> Tuple[bool, Optional[str]]:
    """
    Admin-only: updates a farmer's account status ('active' or 'disabled').
    """
    if new_status not in ["active", "disabled"]:
        return False, "Invalid status. Must be 'active' or 'disabled'."

    if is_mock_mode():
        if uid in _mock_users_store:
            _mock_users_store[uid]["status"] = new_status
            return True, None
        return False, "User not found in mock store."

    try:
        db = get_firestore_client()
        if db is None:
            return False, "Firestore is not connected."

        user_ref = db.collection("users").document(uid)
        user_doc = user_ref.get()
        if not user_doc.exists:
            return False, "User account not found."

        data = user_doc.to_dict() or {}
        if data.get("role") == "admin":
            return False, "Cannot modify administrator account status."

        user_ref.update({"status": new_status})

        # Also disable in Firebase Auth if disabled
        try:
            auth.update_user(uid, disabled=(new_status == "disabled"))
        except Exception as auth_err:
            logger.warning(f"Could not update Firebase Auth disabled flag: {auth_err}")

        return True, None
    except Exception as e:
        logger.exception("Failed to update user status")
        return False, str(e)


def list_all_farmers(limit: int = 100) -> List[Dict[str, Any]]:
    """
    Admin-only: Lists registered farmers from Cloud Firestore.
    """
    if is_mock_mode():
        return [u for u in _mock_users_store.values() if u.get("role") == "farmer"]

    farmers = []
    try:
        db = get_firestore_client()
        if db is None:
            return []
        users_ref = db.collection("users").where("role", "==", "farmer").limit(limit)
        docs = users_ref.stream()
        for doc in docs:
            data = doc.to_dict() or {}
            # Format timestamp
            created_at = data.get("createdAt")
            if created_at and hasattr(created_at, "isoformat"):
                data["createdAt"] = created_at.isoformat()
            farmers.append(data)
    except Exception as e:
        logger.exception("Failed to list farmers from Firestore")
    return farmers


def get_admin_metrics() -> Dict[str, int]:
    """
    Admin-only: Computes aggregate farmer metrics for the dashboard.
    """
    if is_mock_mode():
        farmers = [u for u in _mock_users_store.values() if u.get("role") == "farmer"]
        active = sum(1 for f in farmers if f.get("status") == "active")
        disabled = sum(1 for f in farmers if f.get("status") == "disabled")
        return {"total_farmers": len(farmers), "active_farmers": active, "disabled_farmers": disabled}

    try:
        db = get_firestore_client()
        if db is None:
            return {"total_farmers": 0, "active_farmers": 0, "disabled_farmers": 0}

        farmers_ref = db.collection("users").where("role", "==", "farmer")
        docs = list(farmers_ref.stream())
        total = len(docs)
        active = sum(1 for d in docs if (d.to_dict() or {}).get("status") == "active")
        disabled = total - active
        return {"total_farmers": total, "active_farmers": active, "disabled_farmers": disabled}
    except Exception as e:
        logger.exception("Failed to compute admin metrics")
        return {"total_farmers": 0, "active_farmers": 0, "disabled_farmers": 0}

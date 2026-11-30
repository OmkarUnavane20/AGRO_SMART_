import re
import uuid
from datetime import datetime, timezone
from functools import wraps

import jwt
from flask import Blueprint, current_app, g, jsonify, request
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from werkzeug.security import check_password_hash, generate_password_hash

from database import User, db

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")
EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
MOBILE_PATTERN = re.compile(r"^\+?[0-9]{10,15}$")


def _error(message, status):
    return jsonify({"success": False, "data": None, "error": message}), status


def _token_secret():
    return current_app.config.get("AUTH_TOKEN_SECRET")


def _create_token(user):
    now = int(datetime.now(timezone.utc).timestamp())
    expiry = now + current_app.config["AUTH_TOKEN_TTL_SECONDS"]
    return jwt.encode(
        {"sub": user.id, "iat": now, "exp": expiry},
        _token_secret(),
        algorithm="HS256",
    )


def _user_response(user):
    return {
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "mobile_number": user.mobile_number,
        "preferred_language": user.preferred_language,
        "created_at": user.created_at.isoformat() if user.created_at else None,
    }


def authenticate_request():
    header = request.headers.get("Authorization", "")
    scheme, _, token = header.partition(" ")
    if scheme.lower() != "bearer" or not token:
        return _error("Authentication required. Please log in.", 401)
    secret = _token_secret()
    if not secret:
        return _error("Authentication is not configured on this server.", 503)
    try:
        claims = jwt.decode(token, secret, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return _error("Your session has expired. Please log in again.", 401)
    except jwt.InvalidTokenError:
        return _error("Your session is invalid. Please log in again.", 401)
    user = db.session.get(User, claims.get("sub"))
    if user is None or not user.password_hash:
        return _error("Your account could not be found. Please log in again.", 401)
    g.current_user = user
    return None


def require_auth(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        failure = authenticate_request()
        if failure:
            return failure
        return view(*args, **kwargs)

    return wrapped


@auth_bp.post("/register")
def register():
    if not _token_secret():
        return _error("Authentication is not configured. Set AUTH_TOKEN_SECRET on the server.", 503)
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return _error("A JSON request body is required.", 400)

    raw_name = data.get("full_name")
    raw_email = data.get("email")
    raw_mobile = data.get("mobile_number")
    full_name = raw_name.strip() if isinstance(raw_name, str) else ""
    email = raw_email.strip().lower() if isinstance(raw_email, str) else ""
    mobile_number = raw_mobile.strip() or None if isinstance(raw_mobile, str) else None
    password = data.get("password")
    if not full_name or len(full_name) > 120:
        return _error("Enter a name between 1 and 120 characters.", 400)
    if len(email) > 254 or not EMAIL_PATTERN.fullmatch(email):
        return _error("Enter a valid email address.", 400)
    if raw_mobile is not None and not isinstance(raw_mobile, str):
        return _error("Enter a valid mobile number with 10 to 15 digits.", 400)
    if mobile_number and not MOBILE_PATTERN.fullmatch(mobile_number):
        return _error("Enter a valid mobile number with 10 to 15 digits.", 400)
    if not isinstance(password, str) or len(password) < 8 or not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
        return _error("Password must be at least 8 characters and include a letter and a number.", 400)

    if User.query.filter_by(email=email).first():
        return _error("An account with this email already exists.", 409)
    user = User(
        id=str(uuid.uuid4()),
        full_name=full_name,
        email=email,
        mobile_number=mobile_number,
        password_hash=generate_password_hash(password),
    )
    try:
        db.session.add(user)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return _error("An account with this email already exists.", 409)
    except SQLAlchemyError:
        db.session.rollback()
        current_app.logger.exception("Registration database operation failed")
        return _error("Could not create your account right now. Please try again.", 500)
    return jsonify({"success": True, "data": {"user": _user_response(user)}, "error": None}), 201


@auth_bp.post("/login")
def login():
    if not _token_secret():
        return _error("Authentication is not configured. Set AUTH_TOKEN_SECRET on the server.", 503)
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return _error("A JSON request body is required.", 400)
    email = str(data.get("email", "")).strip().lower()
    password = data.get("password")
    if not EMAIL_PATTERN.fullmatch(email) or not isinstance(password, str) or not password:
        return _error("Enter a valid email address and password.", 400)
    user = User.query.filter_by(email=email).first()
    if user is None or not user.password_hash or not check_password_hash(user.password_hash, password):
        return _error("Email or password is incorrect.", 401)
    return jsonify({
        "success": True,
        "data": {"token": _create_token(user), "user": _user_response(user)},
        "error": None,
    }), 200


@auth_bp.get("/me")
@require_auth
def current_user():
    return jsonify({"success": True, "data": {"user": _user_response(g.current_user)}, "error": None}), 200

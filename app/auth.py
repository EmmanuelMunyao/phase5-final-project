
from functools import wraps

import jwt
from flask import current_app, g, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

from .repository import SiteStore


def hash_password(password):
    return generate_password_hash(password)


def verify_password(password, password_hash):
    return check_password_hash(password_hash, password)


def create_access_token(user):
    return jwt.encode(
        {
            "sub": str(user["id"]),
            "type": "access",
        },
        current_app.config["SECRET_KEY"],
        algorithm="HS256",
    )


def create_refresh_token(user):
    return jwt.encode(
        {
            "sub": str(user["id"]),
            "type": "refresh",
        },
        current_app.config["SECRET_KEY"],
        algorithm="HS256",
    )


def decode_token(token):
    return jwt.decode(
        token,
        current_app.config["SECRET_KEY"],
        algorithms=["HS256"],
    )


def bearer_token():
    header = request.headers.get("Authorization", "")

    if not header.startswith("Bearer "):
        return None

    return header[7:].strip()


def current_user():
    token = bearer_token()

    if not token:
        return None

    try:
        payload = decode_token(token)
    except jwt.PyJWTError:
        return None

    if payload.get("type") != "access":
        return None

    try:
        user_id = int(payload["sub"])
    except (KeyError, TypeError, ValueError):
        return None

    store = SiteStore(current_app.config["DATA_FILE"])
    user = store.get_user(user_id)

    if not user or not user.get("active", False):
        return None

    return user


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        user = current_user()

        if user is None:
            return jsonify({"detail": "authentication required"}), 401

        g.current_user = user
        return view(*args, **kwargs)

    return wrapped

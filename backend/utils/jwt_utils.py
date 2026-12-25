
import jwt
from datetime import datetime, timedelta, timezone
from flask import current_app
from functools import wraps
from flask import request, jsonify, g
from models.user import User
from extensions import db

def generate_access_token(user_id):
    """Generate a JWT access token for an authenticated user."""

    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "user_id": user_id,
        "iat": now,
        "exp": now + current_app.config["JWT_ACCESS_TOKEN_EXPIRES"]
    }

    token = jwt.encode(
        payload,
        current_app.config["JWT_SECRET_KEY"],
        algorithm="HS256"
    )

    return token


def decode_access_token(token):
    """Verify JWT signature and expiration, then return its payload."""

    payload = jwt.decode(
        token,
        current_app.config["JWT_SECRET_KEY"],
        algorithms=["HS256"]
    )

    return payload



def token_required(function):
    @wraps(function)
    def decorated(*args, **kwargs):

        auth_header = request.headers.get("Authorization", "")

        parts = auth_header.split()

        if len(parts) != 2 or parts[0].lower() != "bearer":
            return jsonify({
                "error": "Authorization token is required"
            }), 401

        token = parts[1]

        try:
            payload = decode_access_token(token)

            user_id = payload.get("user_id")

            if user_id is None:
                return jsonify({
                    "error": "Invalid token payload"
                }), 401

            user = db.session.get(User, user_id)

            if not user:
                return jsonify({
                    "error": "User not found"
                }), 401

            g.current_user = user

        except jwt.ExpiredSignatureError:
            return jsonify({
                "error": "Token has expired"
            }), 401

        except jwt.InvalidTokenError:
            return jsonify({
                "error": "Invalid token"
            }), 401

        return function(*args, **kwargs)

    return decorated


import datetime
import hmac
import jwt
import os

from database import db


def login(email: str, password: str):
    normalized_email = email.lower()
    user = db.session.execute(
        "SELECT * FROM users WHERE email = :email",
        {"email": normalized_email},
    ).fetchone()

    if user is None or not hmac.compare_digest(user["password"], password):
        return {"error": "Invalid credentials"}, 401

    return {"token": _generate_token(user)}, 200


def _generate_token(user):
    secret = os.environ.get("JWT_SECRET")
    if not secret:
        raise RuntimeError("JWT_SECRET environment variable is not set")

    payload = {
        "sub": user["id"],
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1),
    }
    return jwt.encode(payload, secret, algorithm="HS256")

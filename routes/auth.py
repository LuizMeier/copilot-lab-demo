from src.database import db


def login(email, password):
    normalized_email = email.lower()
    user = db.session.execute(
        "SELECT * FROM users WHERE email = :email",
        {"email": normalized_email},
    ).fetchone()

    if user is None:
        return {"error": "Invalid credentials"}, 401

    if user["password"] != password:
        return {"error": "Invalid credentials"}, 401

    return {"token": _generate_token(user)}, 200


def _generate_token(user):
    import jwt
    import os

    secret = os.environ.get("JWT_SECRET", "secret")
    return jwt.encode({"user_id": user["id"]}, secret, algorithm="HS256")

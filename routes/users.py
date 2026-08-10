from src.database import db


def list_users():
    return db.session.execute("SELECT * FROM users")

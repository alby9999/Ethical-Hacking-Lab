"""Role-based access control (RBAC) decorators."""

from functools import wraps
from flask import g, jsonify, session
from database.db import get_db


def load_current_user():
    """Load the authenticated user from the signed server session cookie."""
    g.current_user = None
    user_id = session.get("user_id")
    if not user_id:
        return None
    db = get_db()
    user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not user:
        session.clear()
        return None
    g.current_user = user
    return user


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user = load_current_user()
        if user is None:
            return jsonify({"error": "Authentication required. Please sign in to continue."}), 401
        return fn(*args, **kwargs)
    return wrapper


def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user = load_current_user()
        if user is None:
            return jsonify({"error": "Authentication required. Please sign in to continue."}), 401
        if user["role"] != "admin":
            return jsonify({"error": "Access denied. Administrator privileges are required."}), 403
        return fn(*args, **kwargs)
    return wrapper

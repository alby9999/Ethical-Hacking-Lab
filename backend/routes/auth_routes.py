"""Authentication & user profile routes."""

from flask import Blueprint, g, jsonify, request, session
from auth.decorators import load_current_user, login_required
from auth.security import (
    VALID_AVATAR_COLORS,
    VALID_LEVELS,
    hash_password,
    sanitize_text,
    serialize_user,
    validate_email,
    validate_password_strength,
    validate_username,
    verify_password,
)
from database.db import get_db, log_activity

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    username = sanitize_text(data.get("username", ""), 32)
    email = sanitize_text(data.get("email", ""), 120).lower()
    full_name = sanitize_text(data.get("full_name", ""), 80)
    password = data.get("password", "")
    experience_level = sanitize_text(data.get("experience_level", "beginner"), 20).lower()

    if not validate_username(username):
        return jsonify({"error": "Username must be 3–32 characters (letters, numbers, _, ., - only)."}), 400
    if not validate_email(email):
        return jsonify({"error": "Please enter a valid email address."}), 400
    if len(full_name) < 2:
        return jsonify({"error": "Full name must be at least 2 characters."}), 400
    if experience_level not in VALID_LEVELS:
        experience_level = "beginner"

    ok, pwd_error = validate_password_strength(password)
    if not ok:
        return jsonify({"error": pwd_error}), 400

    db = get_db()
    existing = db.execute(
        "SELECT id FROM users WHERE lower(email) = ? OR lower(username) = ?",
        (email, username.lower()),
    ).fetchone()
    if existing:
        return jsonify({"error": "An account with that email or username already exists."}), 409

    # Never assign admin role via public registration
    pwd_hash = hash_password(password)
    cur = db.execute(
        """
        INSERT INTO users (username, email, password_hash, full_name, role, experience_level, avatar_color)
        VALUES (?, ?, ?, ?, 'user', ?, '#06b6d4')
        """,
        (username, email, pwd_hash, full_name, experience_level),
    )
    user_id = cur.lastrowid
    db.execute("UPDATE users SET last_login_at = datetime('now') WHERE id = ?", (user_id,))
    db.commit()

    session.clear()
    session.permanent = True
    session["user_id"] = user_id

    log_activity(user_id, "account_created", "Joined EthicalHack Lab training platform")
    user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return jsonify({"message": "Registration successful.", "user": serialize_user(user)}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = sanitize_text(data.get("email", ""), 120).lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"error": "Email and password are required."}), 400

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE lower(email) = ?", (email,)).fetchone()
    if not user or not verify_password(user["password_hash"], password):
        return jsonify({"error": "Invalid email or password."}), 401

    session.clear()
    session.permanent = True
    session["user_id"] = user["id"]

    db.execute("UPDATE users SET last_login_at = datetime('now') WHERE id = ?", (user["id"],))
    db.commit()

    user = db.execute("SELECT * FROM users WHERE id = ?", (user["id"],)).fetchone()
    return jsonify({"message": "Signed in successfully.", "user": serialize_user(user)})


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Signed out safely."})


@auth_bp.route("/me", methods=["GET"])
def me():
    user = load_current_user()
    if not user:
        return jsonify({"user": None}), 200
    return jsonify({"user": serialize_user(user)})


@auth_bp.route("/profile", methods=["GET"])
@login_required
def get_profile():
    db = get_db()
    user = g.current_user
    uid = user["id"]

    badges = db.execute(
        """
        SELECT b.code, b.title, b.description, b.icon_name, b.accent_color, b.xp_value, ub.awarded_at
        FROM badges b
        LEFT JOIN user_badges ub ON ub.badge_id = b.id AND ub.user_id = ?
        ORDER BY ub.awarded_at IS NULL, b.xp_value ASC
        """,
        (uid,),
    ).fetchall()

    quiz_history = db.execute(
        """
        SELECT id, level, total_questions, correct_answers, score_percent, time_taken_seconds, created_at
        FROM quiz_attempts WHERE user_id = ?
        ORDER BY created_at DESC LIMIT 20
        """,
        (uid,),
    ).fetchall()

    completed_modules = db.execute(
        """
        SELECT m.slug, m.title, m.category, m.difficulty, p.best_score, p.attempts, p.completed_at
        FROM user_module_progress p
        JOIN learning_modules m ON m.id = p.module_id
        WHERE p.user_id = ? AND p.status = 'completed'
        ORDER BY p.completed_at DESC
        """,
        (uid,),
    ).fetchall()

    completed_topics_count = db.execute(
        "SELECT COUNT(*) FROM user_topic_progress WHERE user_id = ?", (uid,)
    ).fetchone()[0]
    total_topics_count = db.execute(
        "SELECT COUNT(*) FROM learning_topics WHERE is_active = 1"
    ).fetchone()[0]
    total_modules_count = db.execute(
        "SELECT COUNT(*) FROM learning_modules WHERE is_active = 1"
    ).fetchone()[0]

    total_xp = sum(b["xp_value"] for b in badges if b["awarded_at"]) + completed_topics_count * 25

    phishing_best = db.execute(
        "SELECT MAX(score_percent) FROM phishing_attempts WHERE user_id = ?", (uid,)
    ).fetchone()[0]

    return jsonify({
        "user": serialize_user(user),
        "stats": {
            "completed_modules": len(completed_modules),
            "total_modules": total_modules_count,
            "completed_topics": completed_topics_count,
            "total_topics": total_topics_count,
            "total_xp": total_xp,
            "badges_earned": sum(1 for b in badges if b["awarded_at"]),
            "total_badges": len(badges),
            "phishing_best_score": round(phishing_best, 1) if phishing_best is not None else None,
        },
        "badges": [dict(b) for b in badges],
        "quiz_history": [dict(q) for q in quiz_history],
        "completed_modules": [dict(m) for m in completed_modules],
    })


@auth_bp.route("/profile", methods=["PUT"])
@login_required
def update_profile():
    data = request.get_json(silent=True) or {}
    full_name = sanitize_text(data.get("full_name", ""), 80)
    bio = sanitize_text(data.get("bio", ""), 260)
    experience_level = sanitize_text(data.get("experience_level", ""), 20).lower()
    avatar_color = sanitize_text(data.get("avatar_color", ""), 12)

    if len(full_name) < 2:
        return jsonify({"error": "Full name must be at least 2 characters."}), 400
    if experience_level not in VALID_LEVELS:
        experience_level = g.current_user["experience_level"]
    if avatar_color not in VALID_AVATAR_COLORS:
        avatar_color = g.current_user["avatar_color"]

    db = get_db()
    db.execute(
        """
        UPDATE users SET full_name = ?, bio = ?, experience_level = ?, avatar_color = ?
        WHERE id = ?
        """,
        (full_name, bio, experience_level, avatar_color, g.current_user["id"]),
    )
    db.commit()
    updated = db.execute("SELECT * FROM users WHERE id = ?", (g.current_user["id"],)).fetchone()
    return jsonify({"message": "Profile updated successfully.", "user": serialize_user(updated)})

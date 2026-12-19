"""Administrator dashboard routes — strictly protected by server-side RBAC."""

import json
from flask import Blueprint, jsonify, request
from auth.decorators import admin_required
from auth.security import VALID_LEVELS, sanitize_text
from database.db import get_db

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")


@admin_bp.route("/stats", methods=["GET"])
@admin_required
def admin_stats():
    db = get_db()
    total_users = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    admin_users = db.execute("SELECT COUNT(*) FROM users WHERE role = 'admin'").fetchone()[0]
    total_modules = db.execute("SELECT COUNT(*) FROM learning_modules WHERE is_active = 1").fetchone()[0]
    total_topics = db.execute("SELECT COUNT(*) FROM learning_topics WHERE is_active = 1").fetchone()[0]
    total_questions = db.execute("SELECT COUNT(*) FROM quiz_questions WHERE is_active = 1").fetchone()[0]
    total_quiz_attempts = db.execute("SELECT COUNT(*) FROM quiz_attempts").fetchone()[0]
    avg_quiz_score = db.execute("SELECT COALESCE(AVG(score_percent), 0) FROM quiz_attempts").fetchone()[0]
    total_completions = db.execute("SELECT COUNT(*) FROM user_module_progress WHERE status = 'completed'").fetchone()[0]

    quiz_by_level = db.execute(
        """
        SELECT level, COUNT(*) AS attempts, ROUND(AVG(score_percent), 1) AS avg_score
        FROM quiz_attempts GROUP BY level
        """
    ).fetchall()

    module_popularity = db.execute(
        """
        SELECT m.title, m.slug, COUNT(p.id) AS completions
        FROM learning_modules m
        LEFT JOIN user_module_progress p ON p.module_id = m.id AND p.status = 'completed'
        GROUP BY m.id
        ORDER BY completions DESC, m.sort_order ASC
        """
    ).fetchall()

    recent_platform_activity = db.execute(
        """
        SELECT a.action_type, a.description, a.created_at, u.username
        FROM activity_logs a
        JOIN users u ON u.id = a.user_id
        ORDER BY a.created_at DESC, a.id DESC
        LIMIT 12
        """
    ).fetchall()

    return jsonify({
        "kpis": {
            "total_users": total_users,
            "admin_users": admin_users,
            "total_modules": total_modules,
            "total_topics": total_topics,
            "total_questions": total_questions,
            "total_quiz_attempts": total_quiz_attempts,
            "avg_quiz_score": round(avg_quiz_score, 1),
            "total_module_completions": total_completions,
        },
        "quiz_by_level": [dict(r) for r in quiz_by_level],
        "module_popularity": [dict(r) for r in module_popularity],
        "recent_activity": [dict(r) for r in recent_platform_activity],
    })


@admin_bp.route("/users", methods=["GET"])
@admin_required
def admin_users():
    db = get_db()
    rows = db.execute(
        """
        SELECT u.id, u.username, u.email, u.full_name, u.role, u.experience_level,
               u.created_at, u.last_login_at,
               (SELECT COUNT(*) FROM user_module_progress p WHERE p.user_id = u.id AND p.status = 'completed') AS completed_modules,
               (SELECT COUNT(*) FROM quiz_attempts q WHERE q.user_id = u.id) AS quiz_attempts,
               (SELECT ROUND(AVG(q.score_percent), 1) FROM quiz_attempts q WHERE q.user_id = u.id) AS avg_quiz_score
        FROM users u
        ORDER BY u.created_at DESC
        """
    ).fetchall()
    return jsonify({"users": [dict(r) for r in rows]})


# --- QUIZ QUESTION MANAGEMENT (CRUD) ---
@admin_bp.route("/questions", methods=["GET"])
@admin_required
def admin_list_questions():
    level = request.args.get("level", "").lower().strip()
    db = get_db()
    if level in VALID_LEVELS:
        rows = db.execute("SELECT * FROM quiz_questions WHERE level = ? ORDER BY id DESC", (level,)).fetchall()
    else:
        rows = db.execute("SELECT * FROM quiz_questions ORDER BY level ASC, id DESC").fetchall()

    return jsonify({
        "questions": [
            {
                "id": r["id"],
                "level": r["level"],
                "category": r["category"],
                "question_text": r["question_text"],
                "options": json.loads(r["options_json"]),
                "correct_index": r["correct_index"],
                "explanation": r["explanation"],
                "is_active": bool(r["is_active"]),
            }
            for r in rows
        ]
    })


@admin_bp.route("/questions", methods=["POST"])
@admin_required
def admin_create_question():
    data = request.get_json(silent=True) or {}
    level = sanitize_text(data.get("level", ""), 20).lower()
    category = sanitize_text(data.get("category", ""), 60)
    question_text = sanitize_text(data.get("question_text", ""), 500)
    options = data.get("options", [])
    correct_index = data.get("correct_index")
    explanation = sanitize_text(data.get("explanation", ""), 600)

    if level not in VALID_LEVELS:
        return jsonify({"error": "Level must be beginner, intermediate, or advanced."}), 400
    if not category or not question_text or not explanation:
        return jsonify({"error": "Category, question text, and explanation are required."}), 400
    if not isinstance(options, list) or len(options) != 4 or any(not sanitize_text(o, 220) for o in options):
        return jsonify({"error": "Provide exactly 4 non-empty answer options."}), 400
    if not isinstance(correct_index, int) or correct_index < 0 or correct_index > 3:
        return jsonify({"error": "Correct option index must be between 0 and 3."}), 400

    clean_options = [sanitize_text(o, 220) for o in options]
    db = get_db()
    cur = db.execute(
        """
        INSERT INTO quiz_questions (level, category, question_text, options_json, correct_index, explanation)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (level, category, question_text, json.dumps(clean_options), correct_index, explanation),
    )
    db.commit()
    return jsonify({"message": "Question created.", "id": cur.lastrowid}), 201


@admin_bp.route("/questions/<int:qid>", methods=["PUT"])
@admin_required
def admin_update_question(qid: int):
    data = request.get_json(silent=True) or {}
    level = sanitize_text(data.get("level", ""), 20).lower()
    category = sanitize_text(data.get("category", ""), 60)
    question_text = sanitize_text(data.get("question_text", ""), 500)
    options = data.get("options", [])
    correct_index = data.get("correct_index")
    explanation = sanitize_text(data.get("explanation", ""), 600)
    is_active = 1 if data.get("is_active", True) else 0

    if level not in VALID_LEVELS:
        return jsonify({"error": "Invalid level."}), 400
    if not category or not question_text or not explanation:
        return jsonify({"error": "Category, question text, and explanation are required."}), 400
    if not isinstance(options, list) or len(options) != 4 or any(not sanitize_text(o, 220) for o in options):
        return jsonify({"error": "Provide exactly 4 non-empty answer options."}), 400
    if not isinstance(correct_index, int) or correct_index < 0 or correct_index > 3:
        return jsonify({"error": "Correct index must be 0–3."}), 400

    db = get_db()
    cur = db.execute(
        """
        UPDATE quiz_questions
        SET level = ?, category = ?, question_text = ?, options_json = ?,
            correct_index = ?, explanation = ?, is_active = ?, updated_at = datetime('now')
        WHERE id = ?
        """,
        (level, category, question_text, json.dumps([sanitize_text(o, 220) for o in options]),
         correct_index, explanation, is_active, qid),
    )
    db.commit()
    if cur.rowcount == 0:
        return jsonify({"error": "Question not found."}), 404
    return jsonify({"message": "Question updated."})


@admin_bp.route("/questions/<int:qid>", methods=["DELETE"])
@admin_required
def admin_delete_question(qid: int):
    db = get_db()
    cur = db.execute("DELETE FROM quiz_questions WHERE id = ?", (qid,))
    db.commit()
    if cur.rowcount == 0:
        return jsonify({"error": "Question not found."}), 404
    return jsonify({"message": "Question deleted."})


# --- LEARNING MODULE MANAGEMENT ---
@admin_bp.route("/modules", methods=["GET"])
@admin_required
def admin_list_modules():
    db = get_db()
    rows = db.execute("SELECT * FROM learning_modules ORDER BY sort_order ASC, id ASC").fetchall()
    return jsonify({"modules": [dict(r) for r in rows]})


@admin_bp.route("/modules/<int:mid>", methods=["PUT"])
@admin_required
def admin_update_module(mid: int):
    data = request.get_json(silent=True) or {}
    title = sanitize_text(data.get("title", ""), 100)
    description = sanitize_text(data.get("description", ""), 400)
    difficulty = sanitize_text(data.get("difficulty", ""), 20).lower()
    duration = int(data.get("duration_minutes", 20) or 20)
    is_active = 1 if data.get("is_active", True) else 0

    if not title or not description:
        return jsonify({"error": "Title and description are required."}), 400
    if difficulty not in VALID_LEVELS:
        return jsonify({"error": "Invalid difficulty."}), 400
    duration = max(5, min(duration, 240))

    db = get_db()
    cur = db.execute(
        """
        UPDATE learning_modules
        SET title = ?, description = ?, difficulty = ?, duration_minutes = ?, is_active = ?
        WHERE id = ?
        """,
        (title, description, difficulty, duration, is_active, mid),
    )
    db.commit()
    if cur.rowcount == 0:
        return jsonify({"error": "Module not found."}), 404
    return jsonify({"message": "Module updated."})

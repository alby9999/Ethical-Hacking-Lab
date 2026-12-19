"""Modules & Learning Center content and completion tracking."""

import json
from flask import Blueprint, g, jsonify
from auth.decorators import login_required
from database.db import award_badge_if_missing, get_db, log_activity, mark_module_completed

learning_bp = Blueprint("learning", __name__, url_prefix="/api")


@learning_bp.route("/modules", methods=["GET"])
@login_required
def list_modules():
    db = get_db()
    uid = g.current_user["id"]
    rows = db.execute(
        """
        SELECT m.*, p.status, p.best_score, p.attempts, p.completed_at
        FROM learning_modules m
        LEFT JOIN user_module_progress p ON p.module_id = m.id AND p.user_id = ?
        WHERE m.is_active = 1
        ORDER BY m.sort_order ASC
        """,
        (uid,),
    ).fetchall()
    return jsonify({"modules": [dict(r) for r in rows]})


@learning_bp.route("/modules/<string:slug>/complete", methods=["POST"])
@login_required
def complete_module(slug: str):
    badges = mark_module_completed(g.current_user["id"], slug)
    return jsonify({"message": "Module marked as completed.", "new_badges": badges})


@learning_bp.route("/learning-center", methods=["GET"])
@login_required
def list_topics():
    db = get_db()
    uid = g.current_user["id"]
    rows = db.execute(
        """
        SELECT t.*, CASE WHEN p.id IS NOT NULL THEN 1 ELSE 0 END AS completed
        FROM learning_topics t
        LEFT JOIN user_topic_progress p ON p.topic_id = t.id AND p.user_id = ?
        WHERE t.is_active = 1
        ORDER BY t.sort_order ASC
        """,
        (uid,),
    ).fetchall()

    topics = []
    for r in rows:
        topics.append({
            "id": r["id"],
            "slug": r["slug"],
            "title": r["title"],
            "category": r["category"],
            "difficulty": r["difficulty"],
            "read_minutes": r["read_minutes"],
            "summary": r["summary"],
            "explanation": r["explanation"],
            "example": json.loads(r["example_json"]),
            "terminology": json.loads(r["terminology_json"]),
            "prevention": json.loads(r["prevention_json"]),
            "objectives": json.loads(r["objectives_json"]),
            "completed": bool(r["completed"]),
        })
    return jsonify({"topics": topics})


@learning_bp.route("/learning-center/<string:slug>/complete", methods=["POST"])
@login_required
def complete_topic(slug: str):
    db = get_db()
    uid = g.current_user["id"]
    topic = db.execute("SELECT id, title FROM learning_topics WHERE slug = ? AND is_active = 1", (slug,)).fetchone()
    if not topic:
        return jsonify({"error": "Learning topic not found."}), 404

    existing = db.execute(
        "SELECT 1 FROM user_topic_progress WHERE user_id = ? AND topic_id = ?",
        (uid, topic["id"]),
    ).fetchone()
    if not existing:
        db.execute("INSERT INTO user_topic_progress (user_id, topic_id) VALUES (?, ?)", (uid, topic["id"]))
        db.commit()
        log_activity(uid, "topic_completed", f"Read lesson: {topic['title']}", "learning-center")

    new_badges = []
    first = award_badge_if_missing(uid, "first_step")
    if first:
        new_badges.append(first)

    # Mark overarching learning-center module complete once all active topics are finished
    total_topics = db.execute("SELECT COUNT(*) FROM learning_topics WHERE is_active = 1").fetchone()[0]
    done_topics = db.execute(
        """
        SELECT COUNT(*) FROM user_topic_progress p
        JOIN learning_topics t ON t.id = p.topic_id
        WHERE p.user_id = ? AND t.is_active = 1
        """,
        (uid,),
    ).fetchone()[0]
    if total_topics > 0 and done_topics >= total_topics:
        new_badges.extend(mark_module_completed(uid, "learning-center", 100.0))

    return jsonify({
        "message": "Lesson marked as completed.",
        "completed_topics": done_topics,
        "total_topics": total_topics,
        "new_badges": new_badges,
    })

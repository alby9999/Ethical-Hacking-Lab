"""Quiz delivery, server-side scoring, and attempt history."""

import json
from flask import Blueprint, g, jsonify, request
from auth.decorators import login_required
from auth.security import VALID_LEVELS
from database.db import award_badge_if_missing, get_db, log_activity, mark_module_completed

quiz_bp = Blueprint("quiz", __name__, url_prefix="/api/quiz")


@quiz_bp.route("/levels", methods=["GET"])
@login_required
def quiz_levels():
    db = get_db()
    uid = g.current_user["id"]
    rows = db.execute(
        "SELECT level, COUNT(*) AS question_count FROM quiz_questions WHERE is_active = 1 GROUP BY level"
    ).fetchall()
    counts = {r["level"]: r["question_count"] for r in rows}

    best_rows = db.execute(
        "SELECT level, MAX(score_percent) AS best_score, COUNT(*) AS attempts FROM quiz_attempts WHERE user_id = ? GROUP BY level",
        (uid,),
    ).fetchall()
    bests = {r["level"]: {"best_score": round(r["best_score"], 1), "attempts": r["attempts"]} for r in best_rows}

    levels = [
        {
            "level": "beginner",
            "title": "Beginner Awareness",
            "description": "Passwords, phishing clues, MFA, ransomware basics, and everyday cyber hygiene.",
            "time_limit_seconds": 600,
            "question_count": counts.get("beginner", 0),
            "best_score": bests.get("beginner", {}).get("best_score"),
            "attempts": bests.get("beginner", {}).get("attempts", 0),
        },
        {
            "level": "intermediate",
            "title": "Intermediate Defense",
            "description": "SQL injection, TCP/UDP, ports, firewalls, passive recon, and access control flaws.",
            "time_limit_seconds": 720,
            "question_count": counts.get("intermediate", 0),
            "best_score": bests.get("intermediate", {}).get("best_score"),
            "attempts": bests.get("intermediate", {}).get("attempts", 0),
        },
        {
            "level": "advanced",
            "title": "Advanced Security Architecture",
            "description": "Memory-hard hashing, Zero Trust, FIDO2 origin binding, CVSS prioritization, and ethics.",
            "time_limit_seconds": 840,
            "question_count": counts.get("advanced", 0),
            "best_score": bests.get("advanced", {}).get("best_score"),
            "attempts": bests.get("advanced", {}).get("attempts", 0),
        },
    ]
    return jsonify({"levels": levels})


@quiz_bp.route("/<string:level>", methods=["GET"])
@login_required
def get_quiz_questions(level: str):
    level = level.lower()
    if level not in VALID_LEVELS:
        return jsonify({"error": "Invalid quiz level. Choose beginner, intermediate, or advanced."}), 400

    db = get_db()
    rows = db.execute(
        """
        SELECT id, level, category, question_text, options_json
        FROM quiz_questions
        WHERE level = ? AND is_active = 1
        ORDER BY id ASC
        """,
        (level,),
    ).fetchall()

    questions = [
        {
            "id": r["id"],
            "level": r["level"],
            "category": r["category"],
            "question_text": r["question_text"],
            "options": json.loads(r["options_json"]),
        }
        for r in rows
    ]
    time_limits = {"beginner": 600, "intermediate": 720, "advanced": 840}
    return jsonify({
        "level": level,
        "time_limit_seconds": time_limits[level],
        "questions": questions,
    })


@quiz_bp.route("/submit", methods=["POST"])
@login_required
def submit_quiz():
    data = request.get_json(silent=True) or {}
    level = str(data.get("level", "")).lower()
    answers = data.get("answers", {})
    time_taken = int(data.get("time_taken_seconds", 0) or 0)
    time_taken = max(0, min(time_taken, 7200))

    if level not in VALID_LEVELS:
        return jsonify({"error": "Invalid quiz level."}), 400
    if not isinstance(answers, dict):
        return jsonify({"error": "Answers must be a JSON object mapping question IDs to selected index."}), 400

    db = get_db()
    rows = db.execute(
        "SELECT * FROM quiz_questions WHERE level = ? AND is_active = 1 ORDER BY id ASC",
        (level,),
    ).fetchall()
    if not rows:
        return jsonify({"error": "No active questions found for this level."}), 404

    correct_count = 0
    breakdown = []
    for q in rows:
        qid_str = str(q["id"])
        raw_sel = answers.get(qid_str, answers.get(q["id"]))
        selected = int(raw_sel) if isinstance(raw_sel, int) or (isinstance(raw_sel, str) and raw_sel.isdigit()) else None
        is_correct = selected == q["correct_index"]
        if is_correct:
            correct_count += 1
        breakdown.append({
            "id": q["id"],
            "category": q["category"],
            "question_text": q["question_text"],
            "options": json.loads(q["options_json"]),
            "selected_index": selected,
            "correct_index": q["correct_index"],
            "is_correct": is_correct,
            "explanation": q["explanation"],
        })

    total = len(rows)
    score_percent = round((correct_count / total) * 100, 1)

    uid = g.current_user["id"]
    db.execute(
        """
        INSERT INTO quiz_attempts (user_id, level, total_questions, correct_answers, score_percent, time_taken_seconds)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (uid, level, total, correct_count, score_percent, time_taken),
    )
    db.commit()

    new_badges = mark_module_completed(uid, f"quiz-{level}", score_percent)
    if level == "beginner" and score_percent >= 70:
        b = award_badge_if_missing(uid, "quiz_rookie")
        if b:
            new_badges.append(b)
    elif level == "intermediate" and score_percent >= 80:
        b = award_badge_if_missing(uid, "quiz_pro")
        if b:
            new_badges.append(b)
    elif level == "advanced" and score_percent >= 80:
        b = award_badge_if_missing(uid, "quiz_master")
        if b:
            new_badges.append(b)

    log_activity(
        uid,
        "quiz_completed",
        f"Scored {score_percent}% ({correct_count}/{total}) on {level.title()} Cybersecurity Quiz",
        f"quiz-{level}",
    )

    return jsonify({
        "level": level,
        "total_questions": total,
        "correct_answers": correct_count,
        "score_percent": score_percent,
        "time_taken_seconds": time_taken,
        "passed": score_percent >= 70.0,
        "breakdown": breakdown,
        "new_badges": new_badges,
    })

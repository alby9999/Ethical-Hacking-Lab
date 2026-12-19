"""Home dashboard analytics and recommendations."""

from datetime import datetime, timezone
from flask import Blueprint, g, jsonify
from auth.decorators import login_required
from database.db import get_db

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/api/dashboard")


@dashboard_bp.route("", methods=["GET"])
@login_required
def get_dashboard():
    db = get_db()
    uid = g.current_user["id"]

    all_modules = db.execute(
        "SELECT * FROM learning_modules WHERE is_active = 1 ORDER BY sort_order ASC"
    ).fetchall()
    completed_rows = db.execute(
        "SELECT module_id, best_score, completed_at FROM user_module_progress WHERE user_id = ? AND status = 'completed'",
        (uid,),
    ).fetchall()
    completed_map = {r["module_id"]: dict(r) for r in completed_rows}

    total_modules = len(all_modules)
    completed_modules = sum(1 for m in all_modules if m["id"] in completed_map)
    progress_percent = round((completed_modules / total_modules) * 100, 1) if total_modules else 0.0

    # Topics progress
    total_topics = db.execute("SELECT COUNT(*) FROM learning_topics WHERE is_active = 1").fetchone()[0]
    completed_topics = db.execute("SELECT COUNT(*) FROM user_topic_progress WHERE user_id = ?", (uid,)).fetchone()[0]

    # Quiz analytics
    quiz_rows = db.execute(
        "SELECT level, score_percent, correct_answers, total_questions, created_at FROM quiz_attempts WHERE user_id = ? ORDER BY created_at ASC",
        (uid,),
    ).fetchall()
    avg_quiz = round(sum(q["score_percent"] for q in quiz_rows) / len(quiz_rows), 1) if quiz_rows else 0.0

    best_by_level = {"beginner": 0, "intermediate": 0, "advanced": 0}
    for q in quiz_rows:
        lvl = q["level"]
        if q["score_percent"] > best_by_level.get(lvl, 0):
            best_by_level[lvl] = round(q["score_percent"], 1)

    # Earned badges & XP
    xp_row = db.execute(
        """
        SELECT COALESCE(SUM(b.xp_value), 0) AS xp, COUNT(ub.id) AS count
        FROM user_badges ub
        JOIN badges b ON b.id = ub.badge_id
        WHERE ub.user_id = ?
        """,
        (uid,),
    ).fetchone()

    # Recent activity
    activities = db.execute(
        "SELECT action_type, description, module_slug, created_at FROM activity_logs WHERE user_id = ? ORDER BY created_at DESC, id DESC LIMIT 8",
        (uid,),
    ).fetchall()

    # Recommended incomplete modules (up to 3)
    recommended = []
    for m in all_modules:
        if m["id"] not in completed_map:
            recommended.append({
                "slug": m["slug"],
                "title": m["title"],
                "category": m["category"],
                "difficulty": m["difficulty"],
                "duration_minutes": m["duration_minutes"],
                "description": m["description"],
                "route_path": m["route_path"],
                "icon_name": m["icon_name"],
            })
        if len(recommended) >= 3:
            break

    # Tip of the day (rotates deterministically by day of year)
    tips = db.execute("SELECT id, category, title, content FROM security_tips ORDER BY id ASC").fetchall()
    day_index = datetime.now(timezone.utc).timetuple().tm_yday
    tip_of_day = dict(tips[day_index % len(tips)]) if tips else None

    # Module category breakdown for Chart.js
    category_counts = {}
    for m in all_modules:
        cat = m["category"]
        if cat not in category_counts:
            category_counts[cat] = {"completed": 0, "total": 0}
        category_counts[cat]["total"] += 1
        if m["id"] in completed_map:
            category_counts[cat]["completed"] += 1

    return jsonify({
        "summary": {
            "total_modules": total_modules,
            "completed_modules": completed_modules,
            "progress_percent": progress_percent,
            "total_topics": total_topics,
            "completed_topics": completed_topics,
            "avg_quiz_score": avg_quiz,
            "quiz_attempts_count": len(quiz_rows),
            "badges_earned": xp_row["count"],
            "total_xp": xp_row["xp"] + completed_topics * 25,
        },
        "charts": {
            "quiz_by_level": best_by_level,
            "quiz_trend": [
                {"label": f"#{i+1} {q['level'].title()}", "score": round(q["score_percent"], 1)}
                for i, q in enumerate(quiz_rows[-8:])
            ],
            "category_progress": [
                {"category": k, "completed": v["completed"], "total": v["total"]}
                for k, v in category_counts.items()
            ],
        },
        "recent_activities": [dict(a) for a in activities],
        "recommended_modules": recommended,
        "tip_of_day": tip_of_day,
        "quick_labs": [
            {"slug": m["slug"], "title": m["title"], "route_path": m["route_path"], "icon_name": m["icon_name"], "difficulty": m["difficulty"], "completed": m["id"] in completed_map}
            for m in all_modules[:5]
        ],
    })

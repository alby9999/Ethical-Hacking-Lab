import sqlite3
from pathlib import Path
from flask import current_app, g


def _ensure_parent_dir(db_path: str) -> None:
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)


def connect_sqlite(db_path: str) -> sqlite3.Connection:
    _ensure_parent_dir(db_path)
    conn = sqlite3.connect(db_path, detect_types=sqlite3.PARSE_DECLTYPES)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA synchronous = NORMAL;")
    conn.execute("PRAGMA temp_store = MEMORY;")
    conn.execute("PRAGMA cache_size = -8000;")
    return conn


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        g.db = connect_sqlite(current_app.config["DATABASE_PATH"])
    return g.db


def close_db(exception=None) -> None:
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_main_schema(db_path: str) -> None:
    schema_file = Path(__file__).resolve().parent / "schema.sql"
    schema_sql = schema_file.read_text(encoding="utf-8")
    conn = connect_sqlite(db_path)
    try:
        conn.executescript(schema_sql)
        conn.commit()
    finally:
        conn.close()


def init_sqli_sandbox_db(db_path: str) -> None:
    """Create a completely isolated fictional SQLite database for the SQLi lab."""
    _ensure_parent_dir(db_path)
    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(
            """
            DROP TABLE IF EXISTS lab_accounts;
            CREATE TABLE lab_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                access_code TEXT NOT NULL,
                full_name TEXT NOT NULL,
                role TEXT NOT NULL,
                department TEXT NOT NULL,
                fake_note TEXT NOT NULL
            );
            INSERT INTO lab_accounts (username, access_code, full_name, role, department, fake_note) VALUES
                ('alice_demo', 'LabDemo-901', 'Alice Morgan (Fictional)', 'student', 'Cyber 101', 'Sample lab note: Complete phishing quiz.'),
                ('bob_demo', 'LabDemo-402', 'Bob Rivera (Fictional)', 'student', 'Network Basics', 'Sample lab note: Review TCP vs UDP chart.'),
                ('carol_mentor', 'Mentor-777', 'Carol Chen (Fictional)', 'instructor', 'Security Faculty', 'Demo instructor record — fictional training data only.'),
                ('sys_demo_admin', 'SandboxOnly-000', 'Sandbox Admin (Fictional)', 'lab_admin', 'Isolated Training Org', 'EXPOSED DEMO RECORD: Imagine if this were real customer data!');
            """
        )
        conn.commit()
    finally:
        conn.close()


def log_activity(user_id: int, action_type: str, description: str, module_slug: str | None = None) -> None:
    """Record safe non-sensitive learning activity in SQLite."""
    db = get_db()
    db.execute(
        """
        INSERT INTO activity_logs (user_id, action_type, description, module_slug)
        VALUES (?, ?, ?, ?)
        """,
        (user_id, action_type[:60], description[:240], module_slug),
    )
    db.commit()


def award_badge_if_missing(user_id: int, badge_code: str) -> dict | None:
    """Award a badge once if the user hasn't earned it yet."""
    db = get_db()
    badge = db.execute("SELECT * FROM badges WHERE code = ?", (badge_code,)).fetchone()
    if not badge:
        return None
    existing = db.execute(
        "SELECT 1 FROM user_badges WHERE user_id = ? AND badge_id = ?",
        (user_id, badge["id"]),
    ).fetchone()
    if existing:
        return None
    db.execute(
        "INSERT INTO user_badges (user_id, badge_id) VALUES (?, ?)",
        (user_id, badge["id"]),
    )
    db.execute(
        "INSERT INTO activity_logs (user_id, action_type, description, module_slug) VALUES (?, ?, ?, ?)",
        (user_id, "badge_earned", f"Unlocked achievement badge: {badge['title']}", None),
    )
    db.commit()
    return dict(badge)


def mark_module_completed(user_id: int, module_slug: str, best_score: float | None = None) -> list[dict]:
    """Mark a module completed for the user and return any newly earned badges."""
    db = get_db()
    module = db.execute("SELECT id, title FROM learning_modules WHERE slug = ?", (module_slug,)).fetchone()
    if not module:
        return []

    existing = db.execute(
        "SELECT id, best_score, attempts FROM user_module_progress WHERE user_id = ? AND module_id = ?",
        (user_id, module["id"]),
    ).fetchone()

    if existing:
        new_best = existing["best_score"]
        if best_score is not None:
            new_best = max(new_best, best_score) if new_best is not None else best_score
        db.execute(
            """
            UPDATE user_module_progress
            SET status = 'completed', best_score = ?, attempts = attempts + 1, updated_at = datetime('now')
            WHERE id = ?
            """,
            (new_best, existing["id"]),
        )
    else:
        db.execute(
            """
            INSERT INTO user_module_progress (user_id, module_id, status, best_score, attempts)
            VALUES (?, ?, 'completed', ?, 1)
            """,
            (user_id, module["id"], best_score),
        )
        db.execute(
            """
            INSERT INTO activity_logs (user_id, action_type, description, module_slug)
            VALUES (?, ?, ?, ?)
            """,
            (user_id, "module_completed", f"Completed module: {module['title']}", module_slug),
        )
    db.commit()

    unlocked = []
    first = award_badge_if_missing(user_id, "first_step")
    if first:
        unlocked.append(first)

    badge_map = {
        "brute-force-lab": "cipher_breaker",
        "phishing-lab": "phish_hunter",
        "sql-injection-lab": "query_guardian",
        "network-security-lab": "packet_watcher",
        "malware-awareness": "malware_defender",
    }
    if module_slug in badge_map:
        b = award_badge_if_missing(user_id, badge_map[module_slug])
        if b:
            unlocked.append(b)

    total_active = db.execute("SELECT COUNT(*) FROM learning_modules WHERE is_active = 1").fetchone()[0]
    done_count = db.execute(
        """
        SELECT COUNT(*) FROM user_module_progress p
        JOIN learning_modules m ON m.id = p.module_id
        WHERE p.user_id = ? AND p.status = 'completed' AND m.is_active = 1
        """,
        (user_id,),
    ).fetchone()[0]
    if total_active > 0 and done_count >= total_active:
        master = award_badge_if_missing(user_id, "cyber_champion")
        if master:
            unlocked.append(master)

    return unlocked

"""Isolated SQL Injection Awareness Lab.

SAFETY NOTICE:
- Uses a COMPLETELY SEPARATE fictional SQLite database (`sqli_sandbox.db`).
- Runs inside a strictly read-only SQLite URI connection (`?mode=ro`) so even
  maliciously shaped payloads cannot modify, insert, or drop tables.
- Blocks multi-statement SQL execution (`execute()`, never `executescript()`).
- Never touches the real application database (`ethicalhack_lab.db`).
"""

import sqlite3
from pathlib import Path
from urllib.parse import quote

SAMPLE_PAYLOADS = [
    {
        "label": "Normal Valid Demo User",
        "username": "alice_demo",
        "access_code": "LabDemo-901",
        "note": "Authenticates exactly one intended fictional user record.",
    },
    {
        "label": "Classic Tautology (OR 1=1 --)",
        "username": "' OR '1'='1' --",
        "access_code": "anything",
        "note": "Demonstrates how unsanitized quotes + '--' rewrite the WHERE clause to always evaluate TRUE and bypass the access code check.",
    },
    {
        "label": "Comment Truncation Attack",
        "username": "sys_demo_admin' --",
        "access_code": "wrong-code",
        "note": "Shows how '--' causes SQL to ignore the password verification portion of the query.",
    },
    {
        "label": "Normal Wrong Password",
        "username": "bob_demo",
        "access_code": "incorrect",
        "note": "Both vulnerable and safe queries properly deny access when no injection syntax is used.",
    },
]


def _open_readonly_sandbox(db_path: str) -> sqlite3.Connection:
    resolved = Path(db_path).resolve().as_posix()
    uri = f"file:{quote(resolved)}?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def _format_rows(rows) -> list[dict]:
    return [
        {
            "id": r["id"],
            "username": r["username"],
            "full_name": r["full_name"],
            "role": r["role"],
            "department": r["department"],
            "fake_note": r["fake_note"],
        }
        for r in rows
    ]


def run_sqli_demo(db_path: str, username: str, access_code: str) -> dict:
    username = (username or "")[:80]
    access_code = (access_code or "")[:80]

    # Visual SQL strings shown side by side for educational clarity
    insecure_sql = (
        f"SELECT id, username, full_name, role, department, fake_note\n"
        f"FROM lab_accounts\n"
        f"WHERE username = '{username}' AND access_code = '{access_code}';"
    )
    safe_sql = (
        "SELECT id, username, full_name, role, department, fake_note\n"
        "FROM lab_accounts\n"
        "WHERE username = ? AND access_code = ?;"
    )

    conn = _open_readonly_sandbox(db_path)
    try:
        # 1. Execute deliberately insecure string-concatenated SELECT on isolated read-only fictional DB
        vulnerable_error = None
        vulnerable_rows = []
        try:
            raw_query = (
                "SELECT id, username, full_name, role, department, fake_note "
                "FROM lab_accounts "
                f"WHERE username = '{username}' AND access_code = '{access_code}'"
            )
            cursor = conn.execute(raw_query)  # Single statement only, read-only DB
            vulnerable_rows = _format_rows(cursor.fetchmany(10))
        except sqlite3.Error as exc:
            vulnerable_error = f"SQL syntax error triggered in vulnerable query: {exc}"

        # 2. Execute secure parameterized query against the exact same fictional DB
        safe_cursor = conn.execute(
            "SELECT id, username, full_name, role, department, fake_note "
            "FROM lab_accounts WHERE username = ? AND access_code = ?",
            (username, access_code),
        )
        safe_rows = _format_rows(safe_cursor.fetchmany(10))
    finally:
        conn.close()

    bypass_detected = len(vulnerable_rows) > 0 and len(safe_rows) == 0
    multiple_exposed = len(vulnerable_rows) > 1

    if vulnerable_error:
        summary = (
            "Your input broke out of the SQL string literal and caused a syntax error in the vulnerable query! "
            "Attackers often probe for syntax errors to map database types. The parameterized query safely handled "
            "the exact same characters as harmless text."
        )
    elif bypass_detected:
        summary = (
            f"SQL Injection Demonstrated! The insecure query returned {len(vulnerable_rows)} fictional record(s) "
            f"WITHOUT knowing the real access code because untrusted input altered the SQL logic. "
            f"The parameterized query treated your input strictly as literal text and returned 0 rows (access denied)."
        )
    elif multiple_exposed:
        summary = f"The insecure query exposed {len(vulnerable_rows)} rows instead of at most 1 user record."
    elif len(safe_rows) == 1 and len(vulnerable_rows) == 1:
        summary = (
            "Valid fictional credentials matched 1 intended record in both queries. Try selecting the "
            "'Classic Tautology (OR 1=1)' or 'Comment Truncation' example above to see the difference!"
        )
    else:
        summary = (
            "Neither query returned any matching fictional account. Try one of the preset demonstration inputs "
            "to observe how unsafe concatenation alters query logic."
        )

    return {
        "inputs": {"username": username, "access_code": access_code},
        "vulnerable": {
            "query_preview": insecure_sql,
            "rows": vulnerable_rows,
            "row_count": len(vulnerable_rows),
            "error": vulnerable_error,
            "access_granted": len(vulnerable_rows) > 0,
        },
        "parameterized": {
            "query_preview": safe_sql,
            "bound_params": [username, access_code],
            "rows": safe_rows,
            "row_count": len(safe_rows),
            "access_granted": len(safe_rows) > 0,
        },
        "bypass_detected": bypass_detected or bool(vulnerable_error),
        "summary": summary,
        "defense_tips": [
            "Always use parameterized queries (prepared statements) or safe ORM methods — never string concatenation.",
            "Enforce strict server-side input validation using allow-lists where formats are known.",
            "Connect web applications with least-privilege database accounts (read/write only needed tables).",
            "Hide raw SQL error messages from users to prevent schema/database fingerprinting.",
        ],
        "isolation_notice": "Executed inside an isolated read-only fictional SQLite sandbox. Main platform database is untouched.",
    }

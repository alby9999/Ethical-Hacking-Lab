"""CLI script to initialize and seed ETHICALHACK LAB SQLite databases."""

import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from config import Config
from database.db import connect_sqlite, init_main_schema, init_sqli_sandbox_db
from database.seed_data import seed_database


def main() -> None:
    print("Initializing main application database...")
    init_main_schema(Config.DATABASE_PATH)
    conn = connect_sqlite(Config.DATABASE_PATH)
    try:
        seed_database(conn)
    finally:
        conn.close()

    print("Initializing isolated fictional SQL Injection sandbox database...")
    init_sqli_sandbox_db(Config.SQLI_SANDBOX_DB_PATH)

    print("Database initialization complete.")
    print(f"  Main DB:    {Config.DATABASE_PATH}")
    print(f"  SQLi Lab:   {Config.SQLI_SANDBOX_DB_PATH}")


if __name__ == "__main__":
    main()

"""Automated pytest suite verifying ETHICALHACK LAB APIs, security, RBAC, and simulations."""

import sys
import tempfile
from pathlib import Path

import pytest

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app import create_app
from config import TestingConfig
from database.db import connect_sqlite, init_main_schema, init_sqli_sandbox_db
from database.seed_data import seed_database


@pytest.fixture()
def test_app():
    with tempfile.TemporaryDirectory() as tmpdir:
        main_db = str(Path(tmpdir) / "test_main.db")
        sqli_db = str(Path(tmpdir) / "test_sqli.db")

        class TempConfig(TestingConfig):
            DATABASE_PATH = main_db
            SQLI_SANDBOX_DB_PATH = sqli_db

        init_main_schema(main_db)
        conn = connect_sqlite(main_db)
        seed_database(conn)
        conn.close()
        init_sqli_sandbox_db(sqli_db)

        app = create_app(TempConfig)
        yield app


@pytest.fixture()
def client(test_app):
    return test_app.test_client()


def login_as(client, email, password):
    return client.post("/api/auth/login", json={"email": email, "password": password})


def test_health_endpoint(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_registration_validation_and_hashed_password(client, test_app):
    # Weak password rejected
    bad = client.post("/api/auth/register", json={
        "username": "weakuser",
        "email": "weak@ethicalhack.lab",
        "full_name": "Weak Test",
        "password": "abc",
    })
    assert bad.status_code == 400

    # Valid registration succeeds and ignores any attempted role escalation
    good = client.post("/api/auth/register", json={
        "username": "new_learner",
        "email": "new@ethicalhack.lab",
        "full_name": "New Learner",
        "password": "StrongPassword99!",
        "role": "admin",
    })
    assert good.status_code == 201
    user = good.get_json()["user"]
    assert user["role"] == "user"
    assert "password_hash" not in user

    # Confirm DB stores scrypt hash, never plaintext
    conn = connect_sqlite(test_app.config["DATABASE_PATH"])
    row = conn.execute("SELECT password_hash FROM users WHERE email = ?", ("new@ethicalhack.lab",)).fetchone()
    conn.close()
    assert row["password_hash"] != "StrongPassword99!"
    assert row["password_hash"].startswith("scrypt:")

    # Duplicate rejected
    dup = client.post("/api/auth/register", json={
        "username": "new_learner",
        "email": "new@ethicalhack.lab",
        "full_name": "Dup",
        "password": "StrongPassword99!",
    })
    assert dup.status_code == 409


def test_auth_protection_and_admin_rbac(client):
    # Unauthenticated blocked
    assert client.get("/api/dashboard").status_code == 401
    assert client.get("/api/admin/stats").status_code == 401

    # Invalid login blocked
    assert login_as(client, "alex@ethicalhack.lab", "WrongPass123").status_code == 401

    # Student login succeeds, but admin endpoints MUST return 403
    assert login_as(client, "alex@ethicalhack.lab", "CyberLearn!2026").status_code == 200
    assert client.get("/api/dashboard").status_code == 200
    assert client.get("/api/admin/stats").status_code == 403
    assert client.get("/api/admin/users").status_code == 403
    assert client.post("/api/admin/questions", json={}).status_code == 403

    # Logout clears session
    assert client.post("/api/auth/logout").status_code == 200
    assert client.get("/api/auth/me").get_json()["user"] is None


def test_brute_force_weak_and_strong_modes(client):
    login_as(client, "alex@ethicalhack.lab", "CyberLearn!2026")

    # 1. Numeric PIN is genuinely found in bounded loop
    pin_res = client.post("/api/sim/brute-force/run", json={
        "sample_password": "4821",
        "mode": "auto",
        "attack_method": "auto",
    }).get_json()
    assert pin_res["matched_in_demo_list"] is True
    assert pin_res["found_value"] == "4821"
    assert pin_res["attempts_executed"] == 4822

    # 2. Dictionary word & rule variation are both found
    weak_res = client.post("/api/sim/brute-force/run", json={
        "sample_password": "summer2026",
        "mode": "weak",
        "attack_method": "dictionary",
    }).get_json()
    assert weak_res["matched_in_demo_list"] is True
    assert weak_res["found_value"] == "summer2026"

    rule_res = client.post("/api/sim/brute-force/run", json={
        "sample_password": "Cat123",
        "mode": "auto",
        "attack_method": "dictionary",
    }).get_json()
    assert rule_res["matched_in_demo_list"] is True
    assert rule_res["find_method"] == "rule_variation"

    # 2b. Everyday simple words & patterns are matched in the curated educational wordlist
    for sample, expected_found in [("banana", True), ("Ocean123", True), ("laptop!", True)]:
        r = client.post("/api/sim/brute-force/run", json={
            "sample_password": sample,
            "mode": "auto",
            "attack_method": "auto",
        }).get_json()
        assert r["matched_in_demo_list"] is expected_found
        assert r["found_value"] == sample

    # 3. Short lowercase word is found in bounded exhaustive search
    alpha_res = client.post("/api/sim/brute-force/run", json={
        "sample_password": "cat",
        "mode": "auto",
        "attack_method": "exhaustive",
    }).get_json()
    assert alpha_res["matched_in_demo_list"] is True
    assert alpha_res["found_value"] == "cat"

    # 4. Strong passphrase resists simulation and returns math estimates
    strong_res = client.post("/api/sim/brute-force/run", json={
        "sample_password": "Cedar-Lantern-Orbit-83!",
        "mode": "strong",
        "attack_method": "exhaustive",
    })
    assert strong_res.status_code == 200
    sd = strong_res.get_json()
    assert sd["matched_in_demo_list"] is False
    assert sd["profile"]["entropy_bits"] > 80
    assert len(sd["comparison_curve"]) >= 5


def test_phishing_scenarios_and_grading(client):
    login_as(client, "alex@ethicalhack.lab", "CyberLearn!2026")
    sc_res = client.get("/api/sim/phishing/scenarios")
    assert sc_res.status_code == 200
    scenarios = sc_res.get_json()["scenarios"]
    assert len(scenarios) >= 10
    # Answers must NOT leak before submission
    assert "is_phishing" not in scenarios[0]

    answers = {str(s["id"]): True for s in scenarios}
    sub = client.post("/api/sim/phishing/submit", json={"answers": answers})
    assert sub.status_code == 200
    report = sub.get_json()
    assert report["total"] == len(scenarios)
    assert 0 <= report["score_percent"] <= 100
    assert len(report["results"]) == len(scenarios)


def test_sqli_sandbox_isolation(client, test_app):
    login_as(client, "alex@ethicalhack.lab", "CyberLearn!2026")

    # Tautology with comment bypasses vulnerable query but parameterized blocks it
    res = client.post("/api/sim/sqli/run", json={
        "username": "' OR '1'='1' --",
        "access_code": "anything",
    })
    assert res.status_code == 200
    data = res.get_json()
    assert data["vulnerable"]["access_granted"] is True
    assert data["vulnerable"]["row_count"] >= 2
    assert data["parameterized"]["access_granted"] is False
    assert data["parameterized"]["row_count"] == 0

    # Valid credentials pass both
    valid = client.post("/api/sim/sqli/run", json={
        "username": "alice_demo",
        "access_code": "LabDemo-901",
    }).get_json()
    assert valid["parameterized"]["row_count"] == 1

    # Destructive payload cannot alter read-only DB or main DB
    client.post("/api/sim/sqli/run", json={
        "username": "x'; DROP TABLE lab_accounts; --",
        "access_code": "x",
    })
    check = client.post("/api/sim/sqli/run", json={
        "username": "alice_demo",
        "access_code": "LabDemo-901",
    }).get_json()
    assert check["parameterized"]["row_count"] == 1


def test_network_and_malware_labs(client):
    login_as(client, "alex@ethicalhack.lab", "CyberLearn!2026")
    raw_scan = client.post("/api/sim/network/scan", json={"device_id": "dev-db", "firewall_hardened": False}).get_json()
    hard_scan = client.post("/api/sim/network/scan", json={"device_id": "dev-db", "firewall_hardened": True}).get_json()
    assert raw_scan["stats"]["high_risk_open"] > 0
    assert hard_scan["stats"]["high_risk_open"] == 0

    mal = client.get("/api/sim/malware/content")
    assert mal.status_code == 200
    assert len(mal.get_json()["malware_types"]) >= 4
    done = client.post("/api/sim/malware/complete")
    assert done.status_code == 200


def test_quiz_scoring_and_learning_center(client):
    login_as(client, "alex@ethicalhack.lab", "CyberLearn!2026")
    for level in ("beginner", "intermediate", "advanced"):
        res = client.get(f"/api/quiz/{level}")
        assert res.status_code == 200
        qs = res.get_json()["questions"]
        assert len(qs) >= 10
        assert "correct_index" not in qs[0]

    # Submit valid quiz attempt
    qs = client.get("/api/quiz/beginner").get_json()["questions"]
    answers = {str(q["id"]): 0 for q in qs}
    sub = client.post("/api/quiz/submit", json={
        "level": "beginner",
        "answers": answers,
        "time_taken_seconds": 120,
    })
    assert sub.status_code == 200
    assert sub.get_json()["total_questions"] == len(qs)

    # Learning center has 11 topics
    lc = client.get("/api/learning-center").get_json()["topics"]
    assert len(lc) >= 11
    comp = client.post(f"/api/learning-center/{lc[2]['slug']}/complete")
    assert comp.status_code == 200


def test_admin_crud_lifecycle(client):
    assert login_as(client, "admin@ethicalhack.lab", "AdminShield!2026").status_code == 200
    assert client.get("/api/admin/stats").status_code == 200
    assert len(client.get("/api/admin/users").get_json()["users"]) >= 2

    # Create question
    created = client.post("/api/admin/questions", json={
        "level": "beginner",
        "category": "Test Cat",
        "question_text": "Is MFA recommended?",
        "options": ["Yes", "No", "Never", "Rarely"],
        "correct_index": 0,
        "explanation": "MFA significantly lowers account takeover risk.",
    })
    assert created.status_code == 201
    qid = created.get_json()["id"]

    # Update question
    upd = client.put(f"/api/admin/questions/{qid}", json={
        "level": "beginner",
        "category": "Auth",
        "question_text": "Is MFA strongly recommended?",
        "options": ["Yes", "No", "Never", "Rarely"],
        "correct_index": 0,
        "explanation": "MFA blocks credential reuse.",
        "is_active": True,
    })
    assert upd.status_code == 200

    # Delete question
    dele = client.delete(f"/api/admin/questions/{qid}")
    assert dele.status_code == 200

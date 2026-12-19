"""REST endpoints for all 5 safe educational simulation labs."""

from flask import Blueprint, current_app, g, jsonify, request
from auth.decorators import login_required
from database.db import get_db, log_activity, mark_module_completed
from simulations.brute_force import ATTACK_METHODS, SAMPLE_WEAK_WORDLIST, run_brute_force_simulation
from simulations.malware_lab import MALWARE_TYPES, SAFE_PRACTICES, WARNING_SIGNS
from simulations.network_lab import FICTIONAL_DEVICES, NETWORK_CONCEPTS, simulate_device_scan
from simulations.phishing import evaluate_phishing_submission, get_public_scenarios
from simulations.sqli_lab import SAMPLE_PAYLOADS, run_sqli_demo

sim_bp = Blueprint("simulations", __name__, url_prefix="/api/sim")


# --- MODULE 2: BRUTE-FORCE ATTACK SIMULATOR ---
@sim_bp.route("/brute-force/meta", methods=["GET"])
@login_required
def brute_force_meta():
    return jsonify({
        "attack_methods": list(ATTACK_METHODS.values()),
        "wordlist_size": len(SAMPLE_WEAK_WORDLIST),
        "sample_weak_examples": ["123456", "password", "qwerty", "summer2026", "cyber123"],
        "sample_strong_examples": ["Cedar-Lantern-Orbit-83!", "Q9!mVx#2Lp@7Rn", "Blue-Harbor-Telescope-41"],
    })


@sim_bp.route("/brute-force/run", methods=["POST"])
@login_required
def brute_force_run():
    data = request.get_json(silent=True) or {}
    # Never log sample_password in activity logs or server stdout!
    sample_password = data.get("sample_password", "")
    mode = data.get("mode", "weak")
    attack_method = data.get("attack_method", "dictionary")
    complexity_label = data.get("complexity_level", "auto")

    if not isinstance(sample_password, str) or not sample_password.strip():
        return jsonify({"error": "Please enter a fictional sample password to simulate."}), 400
    if len(sample_password) > 64:
        return jsonify({"error": "Sample password must be 64 characters or fewer."}), 400

    result = run_brute_force_simulation(
        sample_password=sample_password,
        mode=mode,
        attack_method=attack_method,
        complexity_label=complexity_label,
    )

    new_badges = mark_module_completed(g.current_user["id"], "brute-force-lab")
    log_activity(
        g.current_user["id"],
        "simulation_run",
        f"Ran Brute-Force Simulator ({mode} mode, {attack_method})",
        "brute-force-lab",
    )
    result["new_badges"] = new_badges
    return jsonify(result)


# --- MODULE 3: PHISHING AWARENESS LAB ---
@sim_bp.route("/phishing/scenarios", methods=["GET"])
@login_required
def phishing_scenarios():
    return jsonify({"scenarios": get_public_scenarios()})


@sim_bp.route("/phishing/submit", methods=["POST"])
@login_required
def phishing_submit():
    data = request.get_json(silent=True) or {}
    raw_answers = data.get("answers", {})
    if not isinstance(raw_answers, dict) or not raw_answers:
        return jsonify({"error": "Please classify at least one scenario before submitting."}), 400

    parsed = {}
    for k, v in raw_answers.items():
        try:
            parsed[int(k)] = bool(v)
        except (ValueError, TypeError):
            continue

    report = evaluate_phishing_submission(parsed)
    db = get_db()
    db.execute(
        "INSERT INTO phishing_attempts (user_id, total_scenarios, correct_count, score_percent) VALUES (?, ?, ?, ?)",
        (g.current_user["id"], report["total"], report["correct"], report["score_percent"]),
    )
    db.commit()

    new_badges = mark_module_completed(g.current_user["id"], "phishing-lab", report["score_percent"])
    log_activity(
        g.current_user["id"],
        "phishing_completed",
        f"Scored {report['score_percent']}% ({report['correct']}/{report['total']}) in Phishing Awareness Lab",
        "phishing-lab",
    )
    report["new_badges"] = new_badges
    return jsonify(report)


# --- MODULE 4: SQL INJECTION AWARENESS LAB ---
@sim_bp.route("/sqli/meta", methods=["GET"])
@login_required
def sqli_meta():
    return jsonify({
        "sample_payloads": SAMPLE_PAYLOADS,
        "isolation_notice": "Connected exclusively to a separate read-only fictional SQLite database (sqli_sandbox.db).",
    })


@sim_bp.route("/sqli/run", methods=["POST"])
@login_required
def sqli_run():
    data = request.get_json(silent=True) or {}
    username = data.get("username", "")
    access_code = data.get("access_code", "")
    if not isinstance(username, str) or not isinstance(access_code, str):
        return jsonify({"error": "Invalid input types."}), 400

    result = run_sqli_demo(
        current_app.config["SQLI_SANDBOX_DB_PATH"],
        username=username,
        access_code=access_code,
    )

    new_badges = mark_module_completed(g.current_user["id"], "sql-injection-lab")
    log_activity(
        g.current_user["id"],
        "simulation_run",
        "Tested vulnerable vs parameterized query in SQL Injection Lab",
        "sql-injection-lab",
    )
    result["new_badges"] = new_badges
    return jsonify(result)


# --- MODULE 5: NETWORK SECURITY AWARENESS LAB ---
@sim_bp.route("/network/devices", methods=["GET"])
@login_required
def network_devices():
    return jsonify({
        "devices": [
            {"id": d["id"], "name": d["name"], "ip": d["ip"], "role": d["role"], "risk_level": d["risk_level"], "os_label": d["os_label"], "summary": d["summary"]}
            for d in FICTIONAL_DEVICES
        ],
        "concepts": NETWORK_CONCEPTS,
    })


@sim_bp.route("/network/scan", methods=["POST"])
@login_required
def network_scan():
    data = request.get_json(silent=True) or {}
    device_id = data.get("device_id", "")
    firewall_hardened = bool(data.get("firewall_hardened", False))
    try:
        result = simulate_device_scan(device_id, firewall_hardened=firewall_hardened)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 404

    new_badges = mark_module_completed(g.current_user["id"], "network-security-lab")
    log_activity(
        g.current_user["id"],
        "simulation_run",
        f"Ran simulated port scan on fictional node {result['device']['ip']}",
        "network-security-lab",
    )
    result["new_badges"] = new_badges
    return jsonify(result)


# --- MODULE 6: KEYLOGGER & MALWARE AWARENESS ---
@sim_bp.route("/malware/content", methods=["GET"])
@login_required
def malware_content():
    return jsonify({
        "malware_types": MALWARE_TYPES,
        "warning_signs": WARNING_SIGNS,
        "safe_practices": SAFE_PRACTICES,
        "safety_notice": "No real keystroke logging, spyware, or monitoring runs anywhere on this platform.",
    })


@sim_bp.route("/malware/complete", methods=["POST"])
@login_required
def malware_complete():
    new_badges = mark_module_completed(g.current_user["id"], "malware-awareness", 100.0)
    return jsonify({"message": "Malware Awareness module marked complete.", "new_badges": new_badges})

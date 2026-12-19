# ETHICAL HACK LAB

**An Interactive Ethical Hacking and Cybersecurity Awareness Training Platform**

> **Safety Notice:** ETHICALHACK LAB is strictly an educational awareness project. Every demonstration runs inside isolated local sandboxes using fictional data, predefined sample lists, or bounded mathematical models. It never targets real websites, accounts, networks, or external systems, and never records keystrokes or stores plaintext passwords.

---

## 1. Project Introduction

**ETHICALHACK LAB** is a full-stack web application designed to educate students, beginners, and everyday internet users about ethical hacking principles, common cyberattacks, software vulnerabilities, and practical preventive habits. Combining a modern cybersecurity dashboard with interactive simulations and structured assessments, learners experience *why* weaknesses happen and *how* modern defenses stop them.

---

## 2. Problem Statement

Modern internet users routinely face credential-guessing (brute-force) attacks, deceptive phishing messages, SQL injection flaws, exposed network services, and privacy-stealing malware such as keyloggers. Existing awareness materials are often static slide decks or dense technical manuals that fail to demonstrate real attack mechanics safely—leaving beginners unable to connect security advice (like passphrases, MFA, or parameterized queries) to actual risk reduction.

---

## 3. Project Objectives

- Educate learners interactively about brute-force attacks, phishing, SQL injection, network security, and malware/keylogger threats.
- Provide a **100% safe, isolated, local training environment** with zero risk of harming external systems or leaking credentials.
- Measure knowledge retention via tiered, timed assessments (Beginner, Intermediate, Advanced) with detailed answer explanations.
- Track individual progress, achievements, badges, and quiz trends using persistent SQLite storage.
- Equip educators and administrators with a role-protected dashboard to manage users, quiz banks, and learning modules.

---

## 4. Proposed Solution

ETHICALHACK LAB delivers a unified React + Flask + SQLite platform featuring:
- A visual **Brute-Force Attack Simulator** contrasting weak dictionary guesses against bounded mathematical entropy estimates for strong passphrases.
- A **Phishing Awareness Lab** with 12 fictional emails containing spoofed senders, lookalike URLs, urgency lures, and risky attachments.
- An isolated **SQL Injection Awareness Lab** comparing concatenated queries against parameterized queries on a separate read-only fictional SQLite database.
- A **Network Security Awareness Lab** simulating RFC 5737 subnet scanning (`192.0.2.x`) and firewall hardening rules.
- A **Keylogger & Malware Awareness** module with a harmless in-page visual privacy demo.
- A 3-tier **Cybersecurity Knowledge Quiz** (36 questions total), an **11-topic Learning Center**, **User Profile & Badges**, and an **RBAC-protected Admin Dashboard**.

---

## 5. Existing System Limitations

- Static PDFs or videos lack hands-on feedback and active decision-making.
- Real penetration-testing labs (VMs, live exploit kits) are intimidating, resource-heavy, and risky for beginners.
- Many student awareness projects lack secure authentication, password hashing, parameterized queries, or role-based access control.
- Little visibility into learner progress or weak knowledge areas over time.

---

## 6. Proposed System Advantages

- **Zero-Risk Local Sandboxing:** Runs locally without external targets, live keylogging, or real password cracking.
- **Defense-First Design:** Every attack illustration pairs directly with concrete remediation controls.
- **Production-Grade Security Hygiene:** Uses salted `scrypt` password hashing, `HttpOnly` + `SameSite=Lax` sessions, parameterized queries, strict input validation, security headers, and server-side RBAC.
- **Visual Analytics:** Real-time Chart.js dashboards visualize completion rates, quiz trends, and exponential password entropy.
- **Responsive Experience:** Modern dark-navy glassmorphism UI adapts seamlessly across desktop, tablet, and mobile screens.

---

## 7. Technology Stack

| Layer | Technologies |
| --- | --- |
| **Frontend** | React.js 18, Vite 6, HTML5, CSS3, JavaScript (ES2022), Tailwind CSS 3, Chart.js 4 (`react-chartjs-2`), Lucide React, React Router 7 |
| **Backend** | Python 3, Flask 3.1, Flask-CORS, Werkzeug (`scrypt` hashing), python-dotenv |
| **Database** | SQLite 3 (WAL mode, foreign keys enabled) + isolated read-only `sqli_sandbox.db` |
| **Testing** | Pytest 8.4 (automated API, RBAC, isolation, and scoring test suite) |

---

## 8. System Architecture

See the full Mermaid architecture and database ER diagrams in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

High-level request flow:
```text
Browser (React + Vite :5173)
   │  HTTP JSON + HttpOnly Session Cookie (/api proxy)
   ▼
Flask REST API (:5000)
   ├── Security Headers & CORS Middleware
   ├── RBAC Decorators (@login_required, @admin_required)
   ├── Auth / Dashboard / Learning / Quiz / Admin / Simulations Blueprints
   ├── Main App SQLite DB (backend/data/ethicalhack_lab.db) [parameterized only]
   └── Isolated SQLi Demo DB (backend/data/sqli_sandbox.db) [read-only URI]
```

---

## 9. Module Descriptions

1. **Home Dashboard** — Welcome summary, KPI cards, Chart.js Doughnut/Bar/Line analytics, quick lab launcher, daily cybersecurity tip, recommended modules, and recent activity feed.
2. **Brute-Force Attack Simulator** — Mode A checks a small 34-word educational list against weak sample passwords; Mode B runs a bounded mathematical model computing alphabet size, entropy bits, search space, and estimated crack times across fast hashes, slow `scrypt`/Argon2, and rate-limited logins.
3. **Phishing Awareness Lab** — 12 fictional emails (phishing & legitimate) with disabled URL previews, attachment warnings, red-flag categorization (`sender`, `url`, `urgency`, `attachment`), scoring, and explanations.
4. **SQL Injection Awareness Lab** — Fictional login form executing both an unsafe concatenated query and a safe parameterized query side-by-side against an isolated read-only SQLite database (`sqli_sandbox.db`).
5. **Network Security Awareness** — Guides on IPv4/IPv6, ports, TCP vs UDP, and firewalls, plus a simulated scanner over 5 fictional RFC 5737 subnet nodes with an interactive firewall-hardening toggle.
6. **Keylogger & Malware Awareness** — Educational catalog of malware families, infection vectors, warning signs, safe practices, and an in-memory-only visual input demo (zero global listeners or storage).
7. **Cybersecurity Knowledge Quiz** — 36 questions (12 Beginner, 12 Intermediate, 12 Advanced) with countdown timers, server-side grading, answer explanations, performance reports, and retake support.
8. **Learning Center** — 11 structured lessons covering ethical hacking intro, hacker types, phases, reconnaissance, scanning/enumeration, vulnerability assessment, password security, social engineering, network security, web app security, and responsible disclosure.
9. **User Profile & Progress** — Registration, login/logout, editable profile & avatar color, completed modules, quiz history, XP counter, and 10 unlockable achievement badges.
10. **Admin Dashboard** — Strictly RBAC-protected console (`role='admin'`) displaying platform KPIs, module popularity charts, registered learner table, recent platform activity, full quiz question CRUD, and module management.

---

## 10. Database Structure

Main database (`backend/data/ethicalhack_lab.db`), defined in [backend/database/schema.sql](backend/database/schema.sql):
- `users` — Learner & admin accounts (salted `password_hash`, never plaintext).
- `learning_modules` — Catalog of core platform labs and modules.
- `learning_topics` — 11 Learning Center lessons with JSON examples, terminology, prevention lists, and objectives.
- `user_module_progress` — Completion status, attempts, and best score per user/module.
- `user_topic_progress` — Completed Learning Center lessons per user.
- `quiz_questions` — 36+ multiple-choice questions across Beginner, Intermediate, and Advanced.
- `quiz_attempts` — Historical quiz scores and durations.
- `phishing_attempts` — Historical Phishing Awareness Lab scores.
- `badges` & `user_badges` — Achievement catalog and awarded badges.
- `activity_logs` — Non-sensitive learning history (never records passwords or raw sensitive inputs).
- `security_tips` — Daily cybersecurity awareness tips.

Isolated sandbox database (`backend/data/sqli_sandbox.db`):
- `lab_accounts` — 4 fictional demonstration records queried strictly via read-only SQLite URI (`?mode=ro`).

---

## 11. Installation Instructions

### Prerequisites
- **Python 3.10+**
- **Node.js 18+** & **npm 9+**

### Step 1: Configure Environment Variables
Copy `.env.example` to `.env` and set a strong random `SECRET_KEY`:
```powershell
Copy-Item .env.example .env
```

### Step 2: Set Up Backend & SQLite Databases
```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.venv\Scripts\python.exe backend/database/init_db.py
```

### Step 3: Install Frontend Dependencies
```powershell
npm --prefix frontend install
```

---

## 12. Execution Instructions

Open two terminals in the project root:

**Terminal 1 — Start Flask Backend (`http://127.0.0.1:5000`):**
```powershell
.venv\Scripts\python.exe backend/app.py
```

**Terminal 2 — Start React Vite Frontend (`http://127.0.0.1:5173`):**
```powershell
npm --prefix frontend run dev
```

Visit **http://127.0.0.1:5173** in your browser.

### Pre-Seeded Fictional Demo Accounts
| Role | Email | Password |
| --- | --- | --- |
| Student Learner | `alex@ethicalhack.lab` | `CyberLearn!2026` |
| Administrator | `admin@ethicalhack.lab` | `AdminShield!2026` |

*(You can also register a brand-new learner account directly from the Sign In / Register page.)*

---

## 13. Testing Procedures

Run the automated backend test suite covering health checks, registration, password hashing verification, login/logout, RBAC admin restrictions, Brute-Force Weak/Strong simulations, Phishing grading, SQLi sandbox isolation, Network scan simulation, Quiz scoring, Learning Center completion, and Admin CRUD:

```powershell
.venv\Scripts\pytest.exe backend/tests/test_api.py -v
```

Verify the frontend production bundle compiles cleanly:
```powershell
npm --prefix frontend run build
```

Full manual & security test matrix: [docs/TEST_CASES.md](docs/TEST_CASES.md).

---

## 14. Future Scope

- Optional PDF certificate generation upon completing all 10 modules and passing the Advanced Quiz.
- Interactive Cross-Site Scripting (XSS) escaped vs unescaped sandbox module.
- Multi-language localization for broader global cybersecurity awareness.
- Classroom cohort management allowing instructors to assign weekly awareness challenges.
- Dark/High-contrast accessibility theme toggle and keyboard-only quiz navigation shortcuts.

---

## 15. Screenshots Section

Capture screenshots locally after launching the app and place them inside `docs/screenshots/`:

| Page | Placeholder |
| --- | --- |
| Landing Page | <img width="1917" height="873" alt="image" src="https://github.com/user-attachments/assets/092e846f-df70-41d4-984c-888f79033e7d" />
 |
| Home Dashboard & Analytics | <img width="1917" height="873" alt="image" src="https://github.com/user-attachments/assets/26fc4a08-4e68-4e98-a8be-579ceee01844" />
 |
| Brute-Force Attack Simulator | <img width="1917" height="868" alt="image" src="https://github.com/user-attachments/assets/c9138f05-745b-487a-94b8-2f467731eec3" /> <img width="1917" height="871" alt="image" src="https://github.com/user-attachments/assets/9eef9483-6498-4d6b-be2d-2df8fefffbf3" />

 |
| Phishing Awareness Lab | <img width="1917" height="875" alt="image" src="https://github.com/user-attachments/assets/83a8e0bc-9c8e-4378-9a2d-16e62b67c79b" />
 |
| SQL Injection Lab |<img width="1917" height="877" alt="image" src="https://github.com/user-attachments/assets/0054f77a-ddb4-4c0a-bfc1-7a57153c61c8" />
 |
| Network Security Lab |<img width="1917" height="877" alt="image" src="https://github.com/user-attachments/assets/f11fb8d8-d4d0-40ce-bf8a-805fcba90f14" />
 |
| Malware & Keylogger Awareness | <img width="1917" height="875" alt="image" src="https://github.com/user-attachments/assets/df281b8e-8398-44a6-ac2d-b88b0ad4aa03" />
 |
| Cybersecurity Quiz | <img width="1917" height="872" alt="image" src="https://github.com/user-attachments/assets/f6c82d6c-a65f-4bb9-9a00-611af983591c" />
 |
| Learning Center |<img width="1917" height="872" alt="image" src="https://github.com/user-attachments/assets/62f12521-cc2a-49b0-aad9-e04f17839581" />
 |


# ETHICALHACK LAB — System Architecture & Database Design

## High-Level System Architecture

```mermaid
flowchart LR
    subgraph Client["Frontend (React 18 + Vite + Tailwind + Chart.js)"]
        UI["12 Responsive Pages"]
        Ctx["AuthContext & ToastProvider"]
        API["API Client (credentials: include)"]
    end

    subgraph Server["Backend (Python Flask REST API)"]
        CORS["CORS & Security Headers"]
        RBAC["@login_required / @admin_required"]
        AuthBP["/api/auth/*"]
        DashBP["/api/dashboard"]
        LearnBP["/api/modules & /learning-center"]
        SimBP["/api/sim/* (5 Safe Labs)"]
        QuizBP["/api/quiz/*"]
        AdminBP["/api/admin/*"]
    end

    subgraph Storage["Isolated SQLite Databases"]
        MainDB[("ethicalhack_lab.db\n(WAL, FK, Parameterized)")]
        SandboxDB[("sqli_sandbox.db\n(Read-Only URI, Fictional Data)")]
    end

    UI --> Ctx --> API --> CORS
    CORS --> RBAC
    RBAC --> AuthBP & DashBP & LearnBP & QuizBP & AdminBP
    RBAC --> SimBP
    AuthBP & DashBP & LearnBP & QuizBP & AdminBP --> MainDB
    SimBP --> MainDB
    SimBP -.->|"Read-Only Isolated Lab Query"| SandboxDB
```

## Main Database Entity-Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ USER_MODULE_PROGRESS : tracks
    USERS ||--o{ USER_TOPIC_PROGRESS : reads
    USERS ||--o{ QUIZ_ATTEMPTS : submits
    USERS ||--o{ PHISHING_ATTEMPTS : submits
    USERS ||--o{ USER_BADGES : earns
    USERS ||--o{ ACTIVITY_LOGS : generates
    LEARNING_MODULES ||--o{ USER_MODULE_PROGRESS : measured_in
    LEARNING_TOPICS ||--o{ USER_TOPIC_PROGRESS : measured_in
    BADGES ||--o{ USER_BADGES : awarded_as

    USERS {
        int id PK
        text username UK
        text email UK
        text password_hash
        text full_name
        text role
        text experience_level
        text avatar_color
        text bio
        text created_at
        text last_login_at
    }

    LEARNING_MODULES {
        int id PK
        text slug UK
        text title
        text category
        text difficulty
        int duration_minutes
        text description
        text route_path
        int is_active
    }

    LEARNING_TOPICS {
        int id PK
        text slug UK
        text title
        text category
        text difficulty
        int read_minutes
        text summary
        text explanation
    }

    QUIZ_QUESTIONS {
        int id PK
        text level
        text category
        text question_text
        text options_json
        int correct_index
        text explanation
        int is_active
    }

    QUIZ_ATTEMPTS {
        int id PK
        int user_id FK
        text level
        int total_questions
        int correct_answers
        real score_percent
        int time_taken_seconds
        text created_at
    }

    BADGES {
        int id PK
        text code UK
        text title
        text description
        int xp_value
    }

    ACTIVITY_LOGS {
        int id PK
        int user_id FK
        text action_type
        text description
        text module_slug
        text created_at
    }
```

## Key Security Boundaries

1. **Password Storage:** Salted `scrypt` hashing via Werkzeug; plaintext passwords are never saved or logged.
2. **Session Management:** Signed server cookies marked `HttpOnly` and `SameSite=Lax`.
3. **RBAC Enforcement:** Every `/api/admin/*` route rejects unauthenticated requests (`401`) and non-admin users (`403`) on the backend regardless of frontend state.
4. **SQL Injection Isolation:** Application queries strictly use `?` parameter binding. The educational SQLi demo connects to a *separate* SQLite file opened with `?mode=ro` (read-only) and single-statement execution (`execute()`, never `executescript()`).
5. **No Real Attacks:** Brute-force weak mode checks a 34-word list only; strong mode uses pure logarithm math; network lab serves static RFC 5737 data; malware demo keeps input strictly in ephemeral React state.

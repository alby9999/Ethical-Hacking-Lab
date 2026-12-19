"""Rich educational seed data for ETHICALHACK LAB.
All names, emails, URLs, credentials, and scenarios are strictly fictional.
"""

import json
from auth.security import hash_password

MODULES_SEED = [
    {
        "slug": "brute-force-lab",
        "title": "Brute-Force Attack Simulator",
        "category": "Authentication & Passwords",
        "difficulty": "beginner",
        "duration_minutes": 20,
        "description": "Experience how weak passwords fall rapidly to dictionary guesses while strong passphrases resist bounded mathematical attacks.",
        "route_path": "/labs/brute-force",
        "icon_name": "KeyRound",
        "sort_order": 1,
    },
    {
        "slug": "phishing-lab",
        "title": "Phishing Awareness Lab",
        "category": "Social Engineering",
        "difficulty": "beginner",
        "duration_minutes": 25,
        "description": "Inspect 12 fictional emails and spot spoofed senders, deceptive URLs, urgency manipulation, and risky attachments.",
        "route_path": "/labs/phishing",
        "icon_name": "MailWarning",
        "sort_order": 2,
    },
    {
        "slug": "sql-injection-lab",
        "title": "SQL Injection Awareness Lab",
        "category": "Web Application Security",
        "difficulty": "intermediate",
        "duration_minutes": 20,
        "description": "Compare unsafe string concatenation against parameterized queries inside an isolated fictional training database.",
        "route_path": "/labs/sql-injection",
        "icon_name": "DatabaseZap",
        "sort_order": 3,
    },
    {
        "slug": "network-security-lab",
        "title": "Network Security Lab",
        "category": "Network Defense",
        "difficulty": "intermediate",
        "duration_minutes": 25,
        "description": "Explore IP addressing, TCP vs UDP, firewalls, and inspect simulated open/closed ports across fictional subnet devices.",
        "route_path": "/labs/network-security",
        "icon_name": "Network",
        "sort_order": 4,
    },
    {
        "slug": "malware-awareness",
        "title": "Keylogger & Malware Awareness",
        "category": "Endpoint Protection",
        "difficulty": "beginner",
        "duration_minutes": 20,
        "description": "Learn how malware infects systems, spot warning signs, and view a safe visual demo showing how keyloggers threaten privacy.",
        "route_path": "/labs/malware-awareness",
        "icon_name": "Bug",
        "sort_order": 5,
    },
    {
        "slug": "quiz-beginner",
        "title": "Cybersecurity Quiz — Beginner",
        "category": "Assessment",
        "difficulty": "beginner",
        "duration_minutes": 15,
        "description": "Validate foundational awareness across passwords, phishing, malware, and everyday online safety.",
        "route_path": "/quiz",
        "icon_name": "GraduationCap",
        "sort_order": 6,
    },
    {
        "slug": "quiz-intermediate",
        "title": "Cybersecurity Quiz — Intermediate",
        "category": "Assessment",
        "difficulty": "intermediate",
        "duration_minutes": 18,
        "description": "Test applied knowledge on SQL injection, firewalls, ports, authentication factors, and attack phases.",
        "route_path": "/quiz",
        "icon_name": "Award",
        "sort_order": 7,
    },
    {
        "slug": "quiz-advanced",
        "title": "Cybersecurity Quiz — Advanced",
        "category": "Assessment",
        "difficulty": "advanced",
        "duration_minutes": 20,
        "description": "Challenge yourself on responsible disclosure, cryptographic hashing, zero-trust defense, and layered security controls.",
        "route_path": "/quiz",
        "icon_name": "ShieldCheck",
        "sort_order": 8,
    },
    {
        "slug": "learning-center",
        "title": "Cybersecurity Learning Center",
        "category": "Core Curriculum",
        "difficulty": "beginner",
        "duration_minutes": 45,
        "description": "Master 11 structured lessons covering ethical hacking phases, hacker types, social engineering, and defensive architecture.",
        "route_path": "/learning-center",
        "icon_name": "BookOpen",
        "sort_order": 9,
    },
]

BADGES_SEED = [
    ("first_step", "First Step", "Completed your first module or learning lesson.", "Sparkles", "#06b6d4", 100),
    ("cipher_breaker", "Entropy Explorer", "Completed the Brute-Force Attack Simulator lab.", "KeyRound", "#3b82f6", 150),
    ("phish_hunter", "Phish Hunter", "Completed the Phishing Awareness Lab.", "MailWarning", "#8b5cf6", 150),
    ("query_guardian", "Query Guardian", "Mastered parameterized defense in the SQL Injection Lab.", "DatabaseZap", "#10b981", 200),
    ("packet_watcher", "Packet Watcher", "Explored fictional subnet scanning in the Network Security Lab.", "Network", "#06b6d4", 200),
    ("malware_defender", "Endpoint Defender", "Completed the Keylogger & Malware Awareness module.", "Bug", "#f59e0b", 150),
    ("quiz_rookie", "Quiz Initiate", "Scored 70% or higher on the Beginner Cybersecurity Quiz.", "GraduationCap", "#3b82f6", 150),
    ("quiz_pro", "Cyber Tactician", "Scored 80% or higher on the Intermediate Cybersecurity Quiz.", "Award", "#8b5cf6", 250),
    ("quiz_master", "Security Architect", "Scored 80% or higher on the Advanced Cybersecurity Quiz.", "ShieldCheck", "#10b981", 350),
    ("cyber_champion", "EthicalHack Champion", "Completed all active learning modules on the platform.", "Trophy", "#f59e0b", 500),
]

TIPS_SEED = [
    ("Passwords", "Use Passphrases Over Complex Short Words", "A 16-character passphrase like 'Cedar-Orbit-Lantern-42' is easier to remember and dramatically harder to crack than 'P@ss1!'."),
    ("Phishing", "Inspect the Actual Sender Domain", "Attacking emails often disguise the display name as 'IT Support' while sending from a lookalike domain such as 'support-secure-login.example'."),
    ("Authentication", "Turn On Multi-Factor Authentication (MFA)", "Even if a password leaks in a third-party breach, MFA blocks unauthorized logins by demanding a second verification factor."),
    ("Web Security", "Parameterized Queries Stop SQL Injection", "Never concatenate untrusted user input directly into SQL strings. Prepared statements keep code and data strictly separated."),
    ("Updates", "Patch Software Promptly", "Attackers routinely exploit known flaws in outdated browsers, phones, and routers. Enable automatic security updates wherever possible."),
    ("Networks", "Close Unnecessary Open Ports", "Every exposed service increases your attack surface. Use a firewall to permit only the exact ports required by legitimate applications."),
    ("Privacy", "Watch for Urgent Emotional Triggers", "Messages demanding you act within '15 minutes' or lose access are designed to bypass critical thinking. Pause and verify through official channels."),
    ("Malware", "Avoid Unverified Browser Extensions & Cracks", "Pirated software and unvetted installers frequently bundle spyware, ransomware, or credential-stealing keyloggers."),
    ("Backups", "Follow the 3-2-1 Backup Rule", "Keep 3 copies of important data, on 2 different media types, with 1 copy offline or off-site to recover safely from ransomware."),
    ("Public Wi-Fi", "Use HTTPS & Trusted Connections", "Avoid banking or entering sensitive credentials over open public Wi-Fi without strong encryption and an updated browser."),
    ("Ethics", "Practice Responsible Disclosure", "Always obtain written permission before testing any system, and report flaws privately to the owner so they can fix them safely."),
    ("Password Hygiene", "Stop Reusing Passwords Across Sites", "Credential stuffing replays leaked email/password pairs on other services. A password manager gives every account a unique strong password."),
]

TOPICS_SEED = [
    {
        "slug": "intro-ethical-hacking",
        "title": "Introduction to Ethical Hacking",
        "category": "Foundations",
        "difficulty": "beginner",
        "read_minutes": 6,
        "summary": "Understand how authorized security professionals think like attackers to strengthen defenses before criminals strike.",
        "explanation": "Ethical hacking is the authorized, legal, and methodical practice of testing computer systems, networks, and applications for security weaknesses. Unlike malicious attackers, ethical hackers work under a written scope of permission (Rules of Engagement), document every finding objectively, and help organizations remediate vulnerabilities before they can be exploited. Their goal is not disruption—it is measurable resilience and user protection.",
        "example": {
            "title": "Authorized Campus Portal Review",
            "scenario": "A university hires a certified security tester to examine its student portal over a 5-day window.",
            "outcome": "The tester discovers an outdated login component and submits a private remediation report with steps to patch it before semester registration begins."
        },
        "terminology": [
            {"term": "Authorization", "definition": "Formal written permission defining what systems may be tested and when."},
            {"term": "Attack Surface", "definition": "The sum of all exposed endpoints, accounts, and code paths an attacker might probe."},
            {"term": "Remediation", "definition": "Applying patches, configuration fixes, or controls to eliminate a vulnerability."}
        ],
        "prevention": [
            "Maintain clear asset inventories so unknown systems are never left unmonitored.",
            "Conduct scheduled security awareness training and authorized reviews.",
            "Use defense-in-depth so one mistake never exposes an entire organization."
        ],
        "objectives": [
            "Define ethical hacking and distinguish it from unauthorized intrusion.",
            "Explain the role of written Rules of Engagement.",
            "Identify how ethical testing improves user privacy and system uptime."
        ],
        "sort_order": 1,
    },
    {
        "slug": "types-of-hackers",
        "title": "Types of Hackers",
        "category": "Foundations",
        "difficulty": "beginner",
        "read_minutes": 5,
        "summary": "Learn the key classifications—White Hat, Black Hat, Grey Hat, Hacktivists, and Script Kiddies—by intent and authorization.",
        "explanation": "Security researchers classify actors based on two primary traits: intent and permission. White Hat hackers are authorized defenders such as penetration testers and SOC analysts. Black Hat hackers break laws for profit, sabotage, or espionage. Grey Hat actors operate without explicit permission yet sometimes notify owners after finding flaws—still risky and often illegal. Hacktivists act on ideological causes, while Script Kiddies run pre-built tools without understanding their mechanics.",
        "example": {
            "title": "Bug Bounty vs Unauthorized Trespass",
            "scenario": "A researcher notices an exposed configuration file on a company with a public bug bounty program.",
            "outcome": "Staying strictly within the published scope and submitting the report privately keeps the researcher firmly in the White Hat category."
        },
        "terminology": [
            {"term": "White Hat", "definition": "Authorized security professional protecting systems legally."},
            {"term": "Black Hat", "definition": "Malicious actor exploiting vulnerabilities without permission."},
            {"term": "Bug Bounty", "definition": "A sanctioned program rewarding researchers for safely reporting eligible flaws."}
        ],
        "prevention": [
            "Verify program scope before performing any security research.",
            "Monitor logs for automated scanning patterns typical of opportunistic attackers.",
            "Educate employees on both insider and external threat profiles."
        ],
        "objectives": [
            "Differentiate White, Grey, and Black Hat actors accurately.",
            "Recognize why good intentions never replace legal authorization.",
            "Understand how sanctioned bug bounty programs work."
        ],
        "sort_order": 2,
    },
    {
        "slug": "ethical-hacking-phases",
        "title": "Ethical Hacking Phases",
        "category": "Methodology",
        "difficulty": "beginner",
        "read_minutes": 7,
        "summary": "Walk through the five classic phases: Reconnaissance, Scanning, Gaining Access, Maintaining Access, and Covering Tracks/Reporting.",
        "explanation": "Structured assessments follow a repeatable lifecycle so defenders can anticipate adversary behavior. In ethical engagements, teams begin with Reconnaissance (gathering public context), move to Scanning & Enumeration (identifying active hosts and services), perform controlled Gaining Access validation (proving impact without harm), evaluate Persistence/Maintaining Access risks conceptually, and conclude with clear Reporting and cleanup instead of hiding tracks maliciously.",
        "example": {
            "title": "Five-Phase Tabletop Walkthrough",
            "scenario": "A small healthcare clinic runs an annual security assessment with a contracted team.",
            "outcome": "By stopping safely at proof-of-concept and delivering a prioritized report, the clinic patches high-risk issues with zero downtime."
        },
        "terminology": [
            {"term": "Rules of Engagement", "definition": "Document specifying allowed methods, windows, and emergency contacts."},
            {"term": "Proof of Concept (PoC)", "definition": "Minimal safe demonstration confirming a weakness exists."},
            {"term": "Executive Summary", "definition": "Plain-language risk briefing helping leadership prioritize fixes."}
        ],
        "prevention": [
            "Map defensive alerts (SIEM rules) to every phase of the attack lifecycle.",
            "Limit public metadata exposure to reduce early reconnaissance value.",
            "Track remediation deadlines for every high-severity finding."
        ],
        "objectives": [
            "List all five phases in their logical sequence.",
            "Contrast malicious 'covering tracks' with ethical reporting and cleanup.",
            "Connect each phase to a concrete defensive countermeasure."
        ],
        "sort_order": 3,
    },
    {
        "slug": "reconnaissance",
        "title": "Reconnaissance (Footprinting)",
        "category": "Methodology",
        "difficulty": "beginner",
        "read_minutes": 6,
        "summary": "Discover how passive and active information gathering exposes clues about an organization's digital footprint.",
        "explanation": "Reconnaissance is the preparation phase where testers collect publicly available details before interacting heavily with a target. Passive reconnaissance relies on open sources—company websites, public DNS records, job postings, and press releases—leaving no direct alert on target systems. Active reconnaissance interacts directly with the target, such as verifying reachable servers, and therefore requires explicit authorization.",
        "example": {
            "title": "Oversharing in Public Job Listings",
            "scenario": "A fictional company lists exact legacy software versions and internal tool names in public career ads.",
            "outcome": "Security teams advise generalizing job descriptions so attackers cannot effortlessly tailor exploits."
        },
        "terminology": [
            {"term": "OSINT", "definition": "Open-Source Intelligence collected legally from publicly accessible sources."},
            {"term": "Passive Recon", "definition": "Gathering info without sending packets directly to target infrastructure."},
            {"term": "Digital Footprint", "definition": "The trail of public data left behind by people and organizations online."}
        ],
        "prevention": [
            "Review public websites and repositories for accidental secrets or version leaks.",
            "Remove sensitive metadata from downloadable public documents.",
            "Train staff not to share workplace network details on social media."
        ],
        "objectives": [
            "Distinguish passive from active reconnaissance.",
            "Identify everyday sources of unintended information disclosure.",
            "Apply practical footprint-minimization habits."
        ],
        "sort_order": 4,
    },
    {
        "slug": "scanning-enumeration",
        "title": "Scanning and Enumeration",
        "category": "Network Defense",
        "difficulty": "intermediate",
        "read_minutes": 8,
        "summary": "Explore how defenders and testers map reachable devices, open ports, and service banners safely inside authorized scopes.",
        "explanation": "Scanning identifies live hosts, reachable TCP/UDP ports, and running services. Enumeration digs one layer deeper to catalogue non-sensitive attributes such as shared resources, service versions, or API endpoints. In legitimate defensive work, network administrators run scheduled internal scans to spot unexpected services (like an unauthorized database port left exposed to the internet) and verify firewall policies match design intent.",
        "example": {
            "title": "Spotting a Forgotten Test Server",
            "scenario": "An organization's monthly internal audit finds port 3306 open on a staging machine.",
            "outcome": "Admins immediately restrict database access behind an internal subnet firewall rule."
        },
        "terminology": [
            {"term": "Port", "definition": "A numbered logical endpoint (0–65535) routing traffic to a specific network service."},
            {"term": "Banner Grabbing", "definition": "Reading service greeting messages that may reveal software type and version."},
            {"term": "Firewall ACL", "definition": "Access Control List defining which IP addresses and ports are permitted or blocked."}
        ],
        "prevention": [
            "Follow least-privilege networking: deny all inbound ports by default.",
            "Segment guest, user, server, and admin networks into separate VLANs.",
            "Disable verbose service version banners on internet-facing systems."
        ],
        "objectives": [
            "Explain how scanning differs from enumeration.",
            "Interpret common service ports such as 22, 53, 80, 443, and 3306.",
            "Describe how firewalls reduce exposed attack surface."
        ],
        "sort_order": 5,
    },
    {
        "slug": "vulnerability-assessment",
        "title": "Vulnerability Assessment",
        "category": "Risk Management",
        "difficulty": "intermediate",
        "read_minutes": 7,
        "summary": "Learn how teams systematically discover, score with CVSS, and prioritize weaknesses before exploitation.",
        "explanation": "A vulnerability assessment is a structured process that identifies known security flaws, misconfigurations, and missing patches across software and infrastructure. Unlike full penetration testing (which attempts controlled exploitation to prove chained impact), vulnerability assessments focus on broad visibility and risk ranking using frameworks like CVSS (Common Vulnerability Scoring System) combined with business context.",
        "example": {
            "title": "Prioritizing Two Alerts Wisely",
            "scenario": "Two outdated packages are flagged: one on an isolated offline kiosk and one on a public checkout API.",
            "outcome": "Even if both share a high base score, the public API is patched first because its exposure and business impact are far higher."
        },
        "terminology": [
            {"term": "CVE", "definition": "Common Vulnerabilities and Exposures — standardized public ID for a known flaw."},
            {"term": "CVSS", "definition": "Scoring standard (0.0–10.0) estimating technical severity of a vulnerability."},
            {"term": "Patch Window", "definition": "Defined SLA timeframe for fixing critical, high, and medium risks."}
        ],
        "prevention": [
            "Automate dependency updates and software bill of materials (SBOM) tracking.",
            "Prioritize fixes by combining CVSS score with real-world exposure.",
            "Re-verify patched systems to ensure fixes actually took effect."
        ],
        "objectives": [
            "Differentiate vulnerability assessment from penetration testing.",
            "Explain the purpose of CVE identifiers and CVSS ratings.",
            "Prioritize remediation based on exposure and impact."
        ],
        "sort_order": 6,
    },
    {
        "slug": "password-security",
        "title": "Password Security & Hashing",
        "category": "Authentication & Passwords",
        "difficulty": "beginner",
        "read_minutes": 7,
        "summary": "Master password entropy, modern salted hashing (scrypt, Argon2), password managers, and multi-factor authentication.",
        "explanation": "Strong passwords protect accounts by exponentially expanding the search space attackers must traverse. Length matters far more than random symbol substitutions on short words. On the server side, ethical applications never store plaintext passwords—instead they apply slow, memory-hard salted hashing algorithms such as Argon2 or scrypt so leaked database dumps cannot be reversed rapidly. Pairing unique passwords with MFA neutralizes credential reuse.",
        "example": {
            "title": "Length vs Tricky Substitutions",
            "scenario": "Comparing 'P@ssw0rd' (8 chars, predictable pattern) with 'River-Cactus-Orbit-74' (21 chars, high entropy).",
            "outcome": "Predictable 8-character passwords fall quickly to dictionary rules, while long unique passphrases force astronomical search times."
        },
        "terminology": [
            {"term": "Entropy", "definition": "Measurement (in bits) of password unpredictability against guessing."},
            {"term": "Salted Hash", "definition": "A unique random value combined with each password before one-way hashing."},
            {"term": "MFA", "definition": "Multi-Factor Authentication requiring two or more independent proofs of identity."}
        ],
        "prevention": [
            "Use 14+ character unique passphrases stored inside a reputable password manager.",
            "Enable app-based TOTP or hardware security keys (passkeys/FIDO2) instead of SMS where possible.",
            "Add rate limiting and progressive delays on authentication endpoints."
        ],
        "objectives": [
            "Explain why length beats short complexity patterns.",
            "Understand why websites store salted hashes instead of plaintext passwords.",
            "Choose strong authentication controls for personal and team accounts."
        ],
        "sort_order": 7,
    },
    {
        "slug": "social-engineering",
        "title": "Social Engineering Defense",
        "category": "Social Engineering",
        "difficulty": "beginner",
        "read_minutes": 6,
        "summary": "Recognize psychological manipulation tactics including phishing, pretexting, baiting, and tailgating.",
        "explanation": "Social engineering targets human trust rather than software bugs. Attackers use urgency, authority, fear, or curiosity to persuade victims to reveal credentials, approve fraudulent payments, or open unsafe attachments. Common techniques include phishing (fraudulent emails), smishing (SMS lures), vishing (voice impersonation), pretexting (fabricated stories), baiting (left-behind USB drives), and tailgating (following authorized staff through locked doors).",
        "example": {
            "title": "The 'Urgent CEO Gift Card' Pretext",
            "scenario": "An employee receives a message pretending to be the company director asking for confidential codes during a 'board meeting'.",
            "outcome": "Following verification policy, the employee calls the director using a known internal directory number and exposes the scam."
        },
        "terminology": [
            {"term": "Pretexting", "definition": "Inventing a believable backstory to extract sensitive data or access."},
            {"term": "Spear Phishing", "definition": "Targeted phishing customized for a specific person or department."},
            {"term": "Out-of-Band Verification", "definition": "Confirming a request using a separate trusted channel."}
        ],
        "prevention": [
            "Slow down whenever a message pushes extreme urgency or secrecy.",
            "Verify financial or credential requests via an independent trusted channel.",
            "Never plug unknown USB drives into personal or workplace devices."
        ],
        "objectives": [
            "Identify at least four social engineering techniques.",
            "Spot psychological urgency and authority pressure cues.",
            "Apply out-of-band verification before acting on sensitive requests."
        ],
        "sort_order": 8,
    },
    {
        "slug": "network-security",
        "title": "Network Security Essentials",
        "category": "Network Defense",
        "difficulty": "intermediate",
        "read_minutes": 8,
        "summary": "Build defensive fluency across IP addressing, TCP vs UDP, firewalls, encryption in transit, and segmentation.",
        "explanation": "Every digital interaction traverses networks built on layered protocols. IP addresses route packets between devices, while TCP provides reliable ordered delivery (using a three-way handshake) and UDP prioritizes low-latency speed for DNS or streaming. Defenders secure these channels with TLS/HTTPS encryption, stateful firewalls, intrusion detection systems (IDS), and network segmentation so a compromised guest laptop cannot reach critical internal databases.",
        "example": {
            "title": "Home Router Hardening",
            "scenario": "A household disables default router admin passwords, enables WPA3 encryption, and places smart IoT bulbs on a guest Wi-Fi VLAN.",
            "outcome": "Even if an inexpensive IoT gadget contains a flaw, it remains isolated from family laptops and phones."
        },
        "terminology": [
            {"term": "Three-Way Handshake", "definition": "TCP connection setup using SYN, SYN-ACK, and ACK packets."},
            {"term": "TLS / HTTPS", "definition": "Cryptographic protocol protecting data integrity and confidentiality in transit."},
            {"term": "Segmentation", "definition": "Splitting networks into isolated zones to restrict lateral movement."}
        ],
        "prevention": [
            "Replace default device credentials and keep router firmware updated.",
            "Use WPA3/WPA2-AES on Wi-Fi and isolate untrusted IoT devices.",
            "Enforce HTTPS everywhere and monitor unexpected outbound traffic."
        ],
        "objectives": [
            "Compare TCP and UDP trade-offs accurately.",
            "Explain how firewalls and network segmentation work together.",
            "Apply practical Wi-Fi and remote-access hardening."
        ],
        "sort_order": 9,
    },
    {
        "slug": "web-application-security",
        "title": "Web Application Security",
        "category": "Web Application Security",
        "difficulty": "intermediate",
        "read_minutes": 9,
        "summary": "Understand how common web flaws like SQL Injection, XSS, CSRF, and broken access control occur—and how developers prevent them.",
        "explanation": "Modern web apps process untrusted browser input continuously. When developers mix user data directly into SQL queries, SQL Injection occurs. When unescaped text renders in HTML, Cross-Site Scripting (XSS) can execute malicious scripts. When servers skip authorization checks on admin routes, Broken Access Control lets ordinary users read restricted records. Secure engineering prevents these systematically using parameterized queries, output encoding, CSRF tokens, HttpOnly cookies, and server-side RBAC.",
        "example": {
            "title": "Server-Side Role Enforcement",
            "scenario": "Hiding an 'Admin' button only in frontend JavaScript does not secure the API endpoint.",
            "outcome": "Adding server-side RBAC checks ensures unauthorized HTTP requests receive 403 Forbidden immediately."
        },
        "terminology": [
            {"term": "Parameterized Query", "definition": "Database query template binding untrusted inputs separately from SQL syntax."},
            {"term": "XSS", "definition": "Cross-Site Scripting — injecting untrusted script code into a web page."},
            {"term": "RBAC", "definition": "Role-Based Access Control enforcing permissions according to user role."}
        ],
        "prevention": [
            "Validate and sanitize inputs on the server using allow-lists.",
            "Use prepared statements/ORMs for all database access.",
            "Set HttpOnly, SameSite, and Secure flags on session cookies."
        ],
        "objectives": [
            "Explain the root cause of SQL Injection and XSS.",
            "Describe why frontend-only access control is insufficient.",
            "Identify three core secure-coding defenses for web apps."
        ],
        "sort_order": 10,
    },
    {
        "slug": "ethics-responsible-disclosure",
        "title": "Cybersecurity Ethics & Responsible Disclosure",
        "category": "Ethics & Law",
        "difficulty": "advanced",
        "read_minutes": 7,
        "summary": "Learn legal boundaries, privacy stewardship, and how coordinated vulnerability disclosure protects users worldwide.",
        "explanation": "Technical skill carries serious ethical and legal responsibility. Laws in nearly every country prohibit unauthorized access to computer systems, regardless of curiosity or intent. Responsible (coordinated) disclosure provides a constructive path: when a researcher discovers a flaw legitimately, they minimize exposure, avoid copying user data, report clear reproduction steps privately to the vendor, allow a reasonable remediation window, and publish defensive guidance only after users are protected.",
        "example": {
            "title": "Coordinated Disclosure Timeline",
            "scenario": "A student notices an accidental public misconfiguration while using a school app normally.",
            "outcome": "The student stops immediately, documents only what was seen, emails the IT security contact privately, and earns thanks after the fix goes live."
        },
        "terminology": [
            {"term": "Coordinated Disclosure", "definition": "Private reporting giving vendors time to patch before public details appear."},
            {"term": "Least Exposure", "definition": "Principle of stopping immediately once a risk is verified without inspecting private data."},
            {"term": "Safe Harbor", "definition": "Legal assurance protecting good-faith testers acting strictly within program rules."}
        ],
        "prevention": [
            "Publish a clear security.txt or reporting email so researchers know where to report flaws.",
            "Acknowledge reports promptly and communicate patch timelines transparently.",
            "Practice exclusively inside authorized labs, CTFs, or local sandboxes."
        ],
        "objectives": [
            "Outline the steps of responsible vulnerability disclosure.",
            "Explain why accessing extra records violates privacy ethics even during testing.",
            "Recognize the legal importance of explicit permission and safe harbor."
        ],
        "sort_order": 11,
    },
]

QUIZ_QUESTIONS_SEED = [
    # --- BEGINNER (12 questions) ---
    ("beginner", "Passwords", "Which password is generally the MOST resistant to a brute-force or dictionary attack?",
     ["Summer2026!", "P@ssw0rd1", "Cedar-Lantern-Orbit-83!", "123456789012"], 2,
     "Long, unpredictable passphrases combining multiple unrelated words drastically increase search space compared to short predictable substitutions."),
    ("beginner", "Phishing", "Which clue is a strong warning sign of a phishing email?",
     ["It uses your exact account nickname only", "It pressures you to act immediately or lose your account via a strange link", "It comes from a colleague you spoke with in person", "It contains zero links and asks you to visit the official app directly"], 1,
     "Attackers manufacture false urgency to push victims into clicking deceptive links before checking sender domains or verifying details."),
    ("beginner", "Ethical Hacking", "What separates an ethical (White Hat) hacker from a malicious (Black Hat) hacker?",
     ["The operating system they use", "Having explicit written authorization and acting to improve security", "Using faster computers", "Working only at night"], 1,
     "Authorization, intent, and adherence to legal Rules of Engagement define ethical hacking—never the tools alone."),
    ("beginner", "Authentication", "What is the main benefit of enabling Multi-Factor Authentication (MFA)?",
     ["It lets you use shorter passwords safely", "It stops phishing emails from entering your inbox", "It requires a second proof of identity even if someone guesses or steals your password", "It automatically backs up your photos"], 2,
     "MFA adds an independent defense layer (something you have or are), dramatically blocking account takeover after password leaks."),
    ("beginner", "Malware", "What does a keylogger primarily attempt to do?",
     ["Organize desktop icons automatically", "Secretly record keystrokes to steal passwords, messages, or sensitive data", "Speed up Wi-Fi download rates", "Repair broken system fonts"], 1,
     "Keyloggers silently capture typed input, posing a serious threat to login credentials, banking data, and private conversations."),
    ("beginner", "Best Practices", "What should you do if a pop-up claims your computer has 19 viruses and demands you call a toll-free number?",
     ["Call the number right away and share remote access", "Download the advertised cleaner executable", "Close the browser tab safely without clicking inside the alert, and run your trusted antivirus", "Disable your firewall to test the warning"], 2,
     "Scareware pop-ups are social engineering traps designed to trick users into granting remote access or installing malware."),
    ("beginner", "Passwords", "Why should you avoid reusing the same password on multiple websites?",
     ["Websites automatically reject identical passwords", "A breach on one site lets attackers try the exact same login on your other accounts", "Password reuse slows down internet browsing", "It makes keyboards wear out faster"], 1,
     "Credential stuffing automates replaying leaked email/password pairs across banking, email, and shopping sites."),
    ("beginner", "Network Security", "What does HTTPS (with a valid padlock) primarily protect?",
     ["It guarantees the website is morally trustworthy", "It encrypts traffic between your browser and the website server in transit", "It prevents you from ever typing a phishing password", "It replaces antivirus software"], 1,
     "HTTPS encrypts data traveling across the network against eavesdropping, though phishing sites can still obtain HTTPS certificates."),
    ("beginner", "Social Engineering", "An attacker calls pretending to be IT Support and asks for your one-time MFA code. What should you do?",
     ["Read the code quickly so they can finish maintenance", "Refuse, end the call, and verify through your organization's official support channel", "Text the code instead of saying it aloud", "Disable MFA temporarily"], 1,
     "Legitimate IT staff will never ask you to share your password or one-time MFA code over the phone or email."),
    ("beginner", "Best Practices", "Why is keeping software and operating systems updated so important?",
     ["Updates only change visual themes", "Updates patch newly discovered security vulnerabilities that attackers actively target", "Updates delete all user accounts", "Updates make firewalls unnecessary"], 1,
     "Unpatched vulnerabilities remain one of the most frequent ways malware and ransomware enter personal and business systems."),
    ("beginner", "Malware", "What is ransomware designed to do?",
     ["Clean temporary cache files", "Encrypt or lock victim files and demand payment for a decryption key", "Improve battery life on laptops", "Block suspicious email attachments"], 1,
     "Ransomware disrupts access to data by encrypting it; offline 3-2-1 backups and safe browsing are key defenses."),
    ("beginner", "Phishing", "You receive an unexpected email attachment named 'Invoice_Final.pdf.exe'. Why is it suspicious?",
     ["PDF files cannot contain numbers", "The double extension disguises an executable program (.exe) as a harmless document", "Filenames must never include underscores", "Invoices always arrive via SMS"], 1,
     "Double extensions exploit default OS settings that hide known extensions, tricking users into launching malware."),

    # --- INTERMEDIATE (12 questions) ---
    ("intermediate", "SQL Injection", "Which coding practice is the primary defense against SQL Injection?",
     ["Hiding the database table names in CSS", "Using parameterized queries (prepared statements) that separate SQL code from user data", "Adding a JavaScript alert box on the login form", "Converting the password field to uppercase"], 1,
     "Parameterized queries bind user input strictly as literal data so characters like quotes or '--' cannot alter SQL command logic."),
    ("intermediate", "Network Security", "How does TCP differ from UDP?",
     ["TCP is connectionless and unreliable; UDP uses a three-way handshake", "TCP provides reliable, ordered delivery via a handshake; UDP is faster and connectionless with less overhead", "TCP only works on Wi-Fi; UDP only works on Ethernet", "UDP encrypts all packets automatically"], 1,
     "TCP guarantees ordered delivery (SYN, SYN-ACK, ACK) for web/SSH traffic, while UDP prioritizes speed for DNS, VoIP, and streaming."),
    ("intermediate", "Network Security", "Which standard port is typically used for encrypted HTTPS web traffic?",
     ["Port 21", "Port 23", "Port 80", "Port 443"], 3,
     "HTTPS runs over TLS on TCP port 443 by default, whereas plain HTTP uses port 80, FTP uses 21, and unencrypted Telnet uses 23."),
    ("intermediate", "Brute-Force", "Which server-side control MOST effectively slows down online brute-force login attempts?",
     ["Showing the password length on the login screen", "Implementing rate limiting, progressive delays, lockout thresholds, and MFA", "Changing the submit button color", "Using base64 encoding for passwords"], 1,
     "Rate limiting caps guesses per time window, making online brute-force impractical while MFA protects compromised passwords."),
    ("intermediate", "Ethical Hacking", "During which ethical hacking phase does a tester collect publicly available DNS records and job postings without probing servers directly?",
     ["Passive Reconnaissance", "Maintaining Access", "Gaining Access", "Post-Incident Recovery"], 0,
     "Passive reconnaissance (OSINT) collects open-source information without sending active scan packets to target hosts."),
    ("intermediate", "Firewalls", "What is the primary role of a network firewall?",
     ["To permanently store user passwords", "To filter incoming and outgoing network traffic based on defined security rules", "To write secure application code automatically", "To speed up hard drive encryption"], 1,
     "Firewalls enforce allow/deny policies over IP addresses, ports, and protocols to shrink the exposed attack surface."),
    ("intermediate", "SQL Injection", "Why is the input \"' OR '1'='1\" dangerous inside an unparameterized SQL login query?",
     ["It crashes the monitor resolution", "It can alter the WHERE clause condition to always evaluate TRUE, potentially bypassing authentication", "It encrypts the entire operating system", "It automatically updates server firmware"], 1,
     "When concatenated directly, quotes break out of the string literal and '1'='1' forces the database condition to match rows unintentionally."),
    ("intermediate", "Password Security", "Why do secure backends store salted hashes instead of encrypted or plaintext passwords?",
     ["Hashes take less storage than empty strings", "Salted one-way hashes cannot be reversed directly and resist precomputed rainbow tables", "Plaintext passwords cannot be transmitted over HTTPS", "Hashes automatically stop phishing attacks"], 1,
     "Salted hashing makes every stored hash unique even for identical passwords, defeating rainbow tables and limiting breach impact."),
    ("intermediate", "Network Security", "Which protocol is commonly regarded as insecure because it transmits usernames and passwords in cleartext?",
     ["SSH (Port 22)", "HTTPS (Port 443)", "Telnet (Port 23)", "SFTP (Port 22)"], 2,
     "Telnet sends session data and credentials unencrypted; administrators should always prefer SSH for remote terminal access."),
    ("intermediate", "Web Security", "A user cannot click the 'Admin Panel' button because the UI hides it, yet calling GET /api/admin/users still returns data. What flaw is this?",
     ["Strong Cryptography", "Broken Access Control (missing server-side authorization)", "Network Segmentation", "Proper Input Encoding"], 1,
     "Authorization must always be enforced on the backend API; hiding buttons in client-side UI alone offers zero real security."),
    ("intermediate", "Malware", "Which indicator most strongly suggests a system may be compromised by malware?",
     ["Scheduled OS updates downloading at midnight", "Unexpected outbound network spikes, unknown startup programs, and antivirus mysteriously disabled", "A full recycle bin after deleting downloads", "Using dark mode in a browser"], 1,
     "Unexplained CPU/network usage, disabled security tools, and rogue persistence entries are classic warning signs of infection."),
    ("intermediate", "Phishing", "What is 'spear phishing'?",
     ["Sending generic spam blindly to millions of addresses", "Targeted phishing crafted using research about a specific individual, team, or organization", "Catching malware inside a sandbox", "An email filter rule that blocks attachments"], 1,
     "Spear phishing tailors believable details (names, roles, vendors) to dramatically increase the chance a victim complies."),

    # --- ADVANCED (12 questions) ---
    ("advanced", "Password Security", "Why are memory-hard password hashing algorithms like Argon2 or scrypt preferred over fast hashes like MD5 or SHA-1?",
     ["MD5 only supports numeric passwords", "Argon2/scrypt intentionally consume CPU and memory, dramatically slowing offline GPU brute-force attacks", "SHA-1 cannot be saved in SQLite", "Argon2 automatically verifies email ownership"], 1,
     "Fast hashes let attackers compute billions of guesses per second on GPUs. Slow, memory-hard KDFs neutralize massive parallelism."),
    ("advanced", "Web Security", "Which combination of cookie attributes best protects a server session cookie against XSS theft and cross-site request leakage?",
     ["HttpOnly, Secure, and SameSite=Lax (or Strict)", "Public, Editable, and Domain=*", "No flags so JavaScript can read tokens easily", "Plaintext query string parameter instead of cookies"], 0,
     "HttpOnly blocks document.cookie access from JS, Secure restricts cookies to HTTPS, and SameSite mitigates CSRF risk."),
    ("advanced", "Cryptography", "Approximately how does increasing a random password from 8 characters to 12 characters using the same 94-character ASCII alphabet affect the search space?",
     ["It adds 4 more guesses", "It multiplies the search space by 4", "It multiplies the search space by 94^4 (over 78 million times larger)", "It cuts entropy in half"], 2,
     "Search space grows exponentially as A^L. Each extra character multiplies guesses by the full alphabet size—making length extraordinarily powerful."),
    ("advanced", "Vulnerability Management", "Two vulnerabilities both carry a CVSS base score of 8.8. One affects an internet-facing authentication API; the other affects an air-gapped printer utility. How should a security team prioritize?",
     ["Fix both randomly without context", "Prioritize the internet-facing authentication API first due to real-world exposure and blast radius", "Ignore both because they share the same score", "Delay patching until next year"], 1,
     "Effective risk management combines technical severity (CVSS) with asset criticality, exposure, and active exploitation context."),
    ("advanced", "Ethics & Law", "During normal use of a web platform, a researcher discovers an exposed report belonging to another user. What is the responsible disclosure action?",
     ["Download the entire database to prove the bug is severe", "Stop inspecting further data immediately, document minimal safe evidence, and report privately to the owner", "Post the link publicly on social media immediately", "Sell the finding on an underground forum"], 1,
     "Responsible disclosure minimizes privacy harm ('least exposure'), avoids unauthorized data retention, and allows safe remediation."),
    ("advanced", "Architecture", "What core principle defines a Zero Trust security architecture?",
     ["Trust everything once it connects inside the office Wi-Fi", "Never trust implicitly based on network location; continuously verify identity, device posture, and least privilege", "Remove all passwords and firewalls", "Store all secrets in a shared spreadsheet"], 1,
     "Zero Trust assumes breaches can occur inside perimeters and demands explicit verification and strict authorization for every request."),
    ("advanced", "Network Security", "Why is network segmentation effective against ransomware lateral movement?",
     ["It prevents users from opening browsers", "It isolates compromised segments behind strict firewall rules so malware cannot freely spread to backups and critical servers", "It guarantees zero phishing emails arrive", "It replaces TLS encryption"], 1,
     "Segmentation contains blast radius by blocking unauthorized host-to-host traversal across VLANs and zones."),
    ("advanced", "Web Security", "Which HTTP defense header helps prevent attackers from embedding your login page inside an invisible iframe (clickjacking)?",
     ["Content-Security-Policy (frame-ancestors) / X-Frame-Options", "Accept-Language", "Cache-Control: public", "User-Agent"], 0,
     "Frame-ancestors in CSP (and legacy X-Frame-Options) instruct browsers not to render sensitive pages inside untrusted frames."),
    ("advanced", "Authentication", "Why are FIDO2 / Passkeys considered strongly phishing-resistant compared to SMS OTP codes?",
     ["Passkeys are sent via faster text messages", "They cryptographically bind authentication to the exact legitimate origin domain, defeating lookalike phishing sites", "They use four-digit PINs shared across all websites", "They disable TLS certificate checks"], 1,
     "Public-key origin binding means a browser will never sign an authentication challenge for a spoofed phishing domain."),
    ("advanced", "Operations", "What is the primary purpose of keeping an immutable or offline backup copy in the 3-2-1 backup strategy?",
     ["To double storage costs intentionally", "So ransomware or compromised admin credentials cannot encrypt or delete the recovery copy", "To bypass firewall rules", "To speed up login response times"], 1,
     "Online backups connected with writable credentials are frequently targeted by modern ransomware; offline/immutable copies preserve recoverability."),
    ("advanced", "Incident Response", "In the incident response lifecycle, what is the primary objective of the 'Containment' phase?",
     ["Publishing a blog post before verifying facts", "Limiting ongoing damage and preventing spread while preserving forensic evidence", "Formatting every server before investigating", "Ignoring alerts until weekly review"], 1,
     "Containment stops active harm (e.g., isolating infected endpoints or revoking compromised sessions) without destroying investigation clues."),
    ("advanced", "Database Security", "In a production web app, what database principle minimizes damage even if an attacker somehow finds a SQL flaw?",
     ["Connecting the web app using the database superuser/root account", "Applying least-privilege database roles (e.g., read/write only to required tables, never DROP/ADMIN)", "Storing backups inside the same table", "Disabling foreign key constraints"], 1,
     "Least-privilege DB accounts limit what any compromised query can read, alter, or delete—adding vital defense-in-depth."),
]


def seed_database(conn) -> None:
    """Idempotently populate initial curriculum, quizzes, badges, tips, and demo users."""
    # 1. Learning modules
    for m in MODULES_SEED:
        conn.execute(
            """
            INSERT INTO learning_modules (slug, title, category, difficulty, duration_minutes, description, route_path, icon_name, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(slug) DO UPDATE SET
                title=excluded.title,
                category=excluded.category,
                difficulty=excluded.difficulty,
                duration_minutes=excluded.duration_minutes,
                description=excluded.description,
                route_path=excluded.route_path,
                icon_name=excluded.icon_name,
                sort_order=excluded.sort_order
            """,
            (m["slug"], m["title"], m["category"], m["difficulty"], m["duration_minutes"],
             m["description"], m["route_path"], m["icon_name"], m["sort_order"]),
        )

    # 2. Learning Center topics
    for t in TOPICS_SEED:
        conn.execute(
            """
            INSERT INTO learning_topics (
                slug, title, category, difficulty, read_minutes, summary, explanation,
                example_json, terminology_json, prevention_json, objectives_json, sort_order
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(slug) DO UPDATE SET
                title=excluded.title,
                category=excluded.category,
                difficulty=excluded.difficulty,
                read_minutes=excluded.read_minutes,
                summary=excluded.summary,
                explanation=excluded.explanation,
                example_json=excluded.example_json,
                terminology_json=excluded.terminology_json,
                prevention_json=excluded.prevention_json,
                objectives_json=excluded.objectives_json,
                sort_order=excluded.sort_order
            """,
            (
                t["slug"], t["title"], t["category"], t["difficulty"], t["read_minutes"],
                t["summary"], t["explanation"], json.dumps(t["example"]),
                json.dumps(t["terminology"]), json.dumps(t["prevention"]),
                json.dumps(t["objectives"]), t["sort_order"],
            ),
        )

    # 3. Badges
    for code, title, desc, icon, color, xp in BADGES_SEED:
        conn.execute(
            """
            INSERT INTO badges (code, title, description, icon_name, accent_color, xp_value)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(code) DO UPDATE SET
                title=excluded.title, description=excluded.description,
                icon_name=excluded.icon_name, accent_color=excluded.accent_color, xp_value=excluded.xp_value
            """,
            (code, title, desc, icon, color, xp),
        )

    # 4. Security tips (seed only if empty)
    if conn.execute("SELECT COUNT(*) FROM security_tips").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO security_tips (category, title, content) VALUES (?, ?, ?)",
            TIPS_SEED,
        )

    # 5. Quiz questions (seed only if empty so admin edits aren't overwritten)
    if conn.execute("SELECT COUNT(*) FROM quiz_questions").fetchone()[0] == 0:
        for level, category, q_text, options, correct_idx, explanation in QUIZ_QUESTIONS_SEED:
            conn.execute(
                """
                INSERT INTO quiz_questions (level, category, question_text, options_json, correct_index, explanation)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (level, category, q_text, json.dumps(options), correct_idx, explanation),
            )

    # 6. Fictional demo users (passwords hashed with scrypt — never plaintext in DB)
    demo_student = conn.execute("SELECT id FROM users WHERE email = ?", ("alex@ethicalhack.lab",)).fetchone()
    if not demo_student:
        cur = conn.execute(
            """
            INSERT INTO users (username, email, password_hash, full_name, role, experience_level, avatar_color, bio)
            VALUES (?, ?, ?, ?, 'user', 'beginner', '#06b6d4', ?)
            """,
            (
                "alex_learner",
                "alex@ethicalhack.lab",
                hash_password("CyberLearn!2026"),
                "Alex Rivera",
                "Cybersecurity awareness student practicing safe ethical defense inside EthicalHack Lab.",
            ),
        )
        alex_id = cur.lastrowid

        # Seed realistic sample progress so dashboard charts look vibrant immediately
        for slug, score in [("brute-force-lab", 100.0), ("phishing-lab", 83.3)]:
            mod = conn.execute("SELECT id, title FROM learning_modules WHERE slug = ?", (slug,)).fetchone()
            if mod:
                conn.execute(
                    "INSERT OR IGNORE INTO user_module_progress (user_id, module_id, status, best_score, attempts) VALUES (?, ?, 'completed', ?, 1)",
                    (alex_id, mod["id"], score),
                )
        for tslug in ["intro-ethical-hacking", "types-of-hackers"]:
            topic = conn.execute("SELECT id FROM learning_topics WHERE slug = ?", (tslug,)).fetchone()
            if topic:
                conn.execute(
                    "INSERT OR IGNORE INTO user_topic_progress (user_id, topic_id) VALUES (?, ?)",
                    (alex_id, topic["id"]),
                )
        conn.execute(
            "INSERT INTO quiz_attempts (user_id, level, total_questions, correct_answers, score_percent, time_taken_seconds) VALUES (?, 'beginner', 12, 10, 83.3, 245)",
            (alex_id,),
        )
        conn.execute(
            "INSERT INTO phishing_attempts (user_id, total_scenarios, correct_count, score_percent) VALUES (?, 12, 10, 83.3)",
            (alex_id,),
        )
        for bcode in ["first_step", "cipher_breaker", "phish_hunter", "quiz_rookie"]:
            badge = conn.execute("SELECT id FROM badges WHERE code = ?", (bcode,)).fetchone()
            if badge:
                conn.execute(
                    "INSERT OR IGNORE INTO user_badges (user_id, badge_id) VALUES (?, ?)",
                    (alex_id, badge["id"]),
                )
        conn.executemany(
            "INSERT INTO activity_logs (user_id, action_type, description, module_slug) VALUES (?, ?, ?, ?)",
            [
                (alex_id, "module_completed", "Completed module: Brute-Force Attack Simulator", "brute-force-lab"),
                (alex_id, "phishing_completed", "Scored 83.3% (10/12) in Phishing Awareness Lab", "phishing-lab"),
                (alex_id, "quiz_completed", "Scored 83.3% (10/12) on Beginner Cybersecurity Quiz", "quiz-beginner"),
                (alex_id, "badge_earned", "Unlocked achievement badge: Phish Hunter", None),
            ],
        )

    demo_admin = conn.execute("SELECT id FROM users WHERE email = ?", ("admin@ethicalhack.lab",)).fetchone()
    if not demo_admin:
        conn.execute(
            """
            INSERT INTO users (username, email, password_hash, full_name, role, experience_level, avatar_color, bio)
            VALUES (?, ?, ?, ?, 'admin', 'advanced', '#8b5cf6', ?)
            """,
            (
                "sec_admin",
                "admin@ethicalhack.lab",
                hash_password("AdminShield!2026"),
                "Dr. Maya Patel",
                "Platform administrator and cybersecurity curriculum architect.",
            ),
        )

    conn.commit()

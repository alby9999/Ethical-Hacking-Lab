"""12 Fictional Phishing Awareness Scenarios for safe interactive training.
All sender domains use `.example` / `.local` fictional training addresses.
"""

PHISHING_SCENARIOS = [
    {
        "id": 1,
        "is_phishing": True,
        "difficulty": "beginner",
        "sender_name": "Campus IT Helpdesk",
        "sender_email": "support@university-portal-verify.example",
        "subject": "URGENT: Your Student Email Will Be Deleted in 2 Hours!",
        "date": "Mon, 09:14 AM",
        "attachment": None,
        "url_preview": "http://verify-account-now.campus-reset.example/login",
        "body": "Dear Student,\n\nOur automated system flagged suspicious activity on your mailbox. Click the button below within 2 HOURS and re-enter your password to keep your email active. Failure to comply will result in permanent deletion.\n\n[Keep My Account Active]\n\n— IT Security Team",
        "red_flags": [
            {"type": "sender", "detail": "Suspicious lookalike domain: 'university-portal-verify.example' instead of the official campus domain."},
            {"type": "url", "detail": "Unencrypted HTTP link pointing to an unrelated external domain 'campus-reset.example'."},
            {"type": "urgency", "detail": "Threatens permanent deletion within 2 hours to panic the reader into skipping checks."},
        ],
        "explanation": "This is a classic urgency-based credential phishing lure. Legitimate IT teams never threaten immediate account deletion or demand passwords via emailed links.",
    },
    {
        "id": 2,
        "is_phishing": False,
        "difficulty": "beginner",
        "sender_name": "EthicalHack Lab Library",
        "sender_email": "notifications@library.campus.example",
        "subject": "Friendly Reminder: Book Due This Friday",
        "date": "Mon, 11:02 AM",
        "attachment": None,
        "url_preview": None,
        "body": "Hello Alex,\n\nThis is a courtesy reminder that 'Introduction to Network Defense' is due back on Friday, December 25 at the Main Library front desk. You can renew it anytime by signing in directly through the official campus portal or visiting us in person.\n\nThank you,\nCampus Library Desk",
        "red_flags": [],
        "explanation": "This is a legitimate notification. It uses no urgent threats, asks for zero passwords or sensitive data, includes no suspicious links or attachments, and directs the reader to sign in independently.",
    },
    {
        "id": 3,
        "is_phishing": True,
        "difficulty": "beginner",
        "sender_name": "Payroll & HR Dept",
        "sender_email": "hr-bonus-team@payrol1-updates.example",
        "subject": "Action Required: Year-End Bonus Statement Attached",
        "date": "Tue, 08:41 AM",
        "attachment": "Bonus_Statement_2026.pdf.exe",
        "url_preview": None,
        "body": "Hi Employee,\n\nPlease review your confidential year-end bonus adjustment immediately by opening the attached statement on your desktop computer. Do not forward this message.\n\nRegards,\nPayroll Office",
        "red_flags": [
            {"type": "sender", "detail": "Typosquatting domain 'payrol1-updates.example' swaps the letter 'l' for the digit '1'."},
            {"type": "attachment", "detail": "Dangerous double extension '.pdf.exe' disguises an executable program as a PDF document."},
            {"type": "urgency", "detail": "Secrecy cue ('Do not forward') paired with immediate curiosity trigger ('bonus adjustment')."},
        ],
        "explanation": "Typosquatted domains plus double-extension executable attachments are high-risk malware delivery traps.",
    },
    {
        "id": 4,
        "is_phishing": True,
        "difficulty": "beginner",
        "sender_name": "CloudBank Alerts",
        "sender_email": "security@cloudbank-alert-center.example",
        "subject": "Unusual $1,249.00 Transfer Pending — Cancel Immediately",
        "date": "Tue, 03:22 PM",
        "attachment": None,
        "url_preview": "https://cloudbank.secure-auth-check.example/cancel",
        "body": "ALERT: We detected a pending wire transfer of $1,249.00 to an unknown recipient. If you did NOT authorize this transaction, click below immediately to verify your card PIN and one-time SMS code.\n\n[Cancel Transfer Now]",
        "red_flags": [
            {"type": "sender", "detail": "Sender domain is 'cloudbank-alert-center.example' rather than the official bank domain."},
            {"type": "url", "detail": "Deceptive subdomain trick: 'cloudbank' appears BEFORE the actual domain 'secure-auth-check.example'."},
            {"type": "urgency", "detail": "Asks for card PIN and one-time MFA code — real banks never request these via email."},
        ],
        "explanation": "Phishing sites often use HTTPS and place trusted brand names in subdomains to look genuine. Always read the real root domain right before the first single slash.",
    },
    {
        "id": 5,
        "is_phishing": False,
        "difficulty": "beginner",
        "sender_name": "Course Instructor — Prof. Chen",
        "sender_email": "carol.chen@cs-faculty.campus.example",
        "subject": "Updated Study Guide for Next Week's Review",
        "date": "Wed, 10:15 AM",
        "attachment": "Week6_Study_Outline.pdf",
        "url_preview": None,
        "body": "Hi Class,\n\nAs promised during Tuesday's lecture, here is the PDF study outline summarizing TCP vs UDP and firewall concepts. Let me know during office hours on Thursday if you have questions.\n\nBest,\nProf. Carol Chen",
        "red_flags": [],
        "explanation": "This email is expected from a known course instructor, carries a standard single-extension PDF matching the lecture topic, and asks for no credentials or urgent actions.",
    },
    {
        "id": 6,
        "is_phishing": True,
        "difficulty": "intermediate",
        "sender_name": "CEO — Jordan Lee (via Mobile)",
        "sender_email": "jordan.lee.exec99@free-mail-box.example",
        "subject": "Quick Favor — Confidential",
        "date": "Wed, 01:48 PM",
        "attachment": None,
        "url_preview": None,
        "body": "Are you at your desk? I'm stuck in an investor meeting and need you to purchase 5 digital gift cards right away for client appreciation. Email me the redemption codes directly. I'll reimburse you tonight — please keep this quiet.",
        "red_flags": [
            {"type": "sender", "detail": "Executive impersonation sent from an unrelated personal free-mail address."},
            {"type": "urgency", "detail": "Combines authority pressure, unavailability ('stuck in a meeting'), and secrecy ('keep this quiet')."},
        ],
        "explanation": "This is Business Email Compromise (BEC) / CEO Fraud. No link or attachment is needed—pure psychological manipulation pushes victims into buying untraceable gift cards.",
    },
    {
        "id": 7,
        "is_phishing": True,
        "difficulty": "intermediate",
        "sender_name": "FastShip Delivery",
        "sender_email": "tracking@fastshlp-parcel.example",
        "subject": "Package Delivery Failed — Pay $2.95 Redelivery Fee",
        "date": "Thu, 07:30 AM",
        "attachment": None,
        "url_preview": "https://redelivery-fee.fastshlp-parcel.example/pay",
        "body": "Your parcel #FS-88412 could not be delivered because of an incomplete street address. Pay a small $2.95 redelivery fee within 24 hours or your item will be returned to sender.",
        "red_flags": [
            {"type": "sender", "detail": "Misspelled homoglyph domain: 'fastshlp' replaces 'i' with 'l'."},
            {"type": "url", "detail": "Redirects to a payment form on the spoofed lookalike domain."},
            {"type": "urgency", "detail": "Small fee lowers suspicion while harvesting full credit card details."},
        ],
        "explanation": "Smishing and phishing parcel lures ask for tiny redelivery fees purely to steal card numbers, billing info, and CVV codes.",
    },
    {
        "id": 8,
        "is_phishing": False,
        "difficulty": "intermediate",
        "sender_name": "GitHost Security Notices",
        "sender_email": "no-reply@githost-platform.example",
        "subject": "Security Notice: New Sign-In From Your Saved Device",
        "date": "Thu, 04:05 PM",
        "attachment": None,
        "url_preview": None,
        "body": "Hi Alex,\n\nWe noticed a new sign-in to your account on Chrome (Windows) at 4:04 PM. If this was you, no action is needed. If you do not recognize this sign-in, open your GitHost app directly and navigate to Settings → Security to revoke active sessions and update your password.\n\nWe never include sign-in links in security alerts.",
        "red_flags": [],
        "explanation": "Well-designed security alerts inform you clearly without embedding credential-entry links, explicitly guiding you to navigate to your account settings manually.",
    },
    {
        "id": 9,
        "is_phishing": True,
        "difficulty": "intermediate",
        "sender_name": "Microsoft 365 Voicemail",
        "sender_email": "voicemail-auto@audio-notify-hub.example",
        "subject": "You Have (1) New Encrypted Voicemail Message",
        "date": "Fri, 09:50 AM",
        "attachment": "Voicemail_Message_0950.html",
        "url_preview": None,
        "body": "A caller left a 1m 42s voicemail message. Open the attached HTML file to sign in with your work email password and listen securely.",
        "red_flags": [
            {"type": "sender", "detail": "Does not originate from an official corporate communications domain."},
            {"type": "attachment", "detail": "Unexpected '.html' attachment — commonly opens a fake offline login form to steal credentials."},
        ],
        "explanation": "HTML smuggling and fake HTML login attachments often bypass simple URL scanners because the phishing form lives inside the attachment itself.",
    },
    {
        "id": 10,
        "is_phishing": True,
        "difficulty": "advanced",
        "sender_name": "Vendor Billing Update",
        "sender_email": "accounts@acme-supp1y.example",
        "subject": "Updated Bank Routing Details for Invoice #4089",
        "date": "Fri, 02:18 PM",
        "attachment": "Updated_Wire_Instructions.docx",
        "url_preview": None,
        "body": "Hello Accounts Payable,\n\nWe recently changed banking partners. Please update our direct deposit account to the new routing number inside the attached Word document before paying Invoice #4089 this Friday. Please enable macros if formatting looks scrambled.\n\nThanks,\nAcme Supply Billing",
        "red_flags": [
            {"type": "sender", "detail": "Subtle digit swap in domain ('supp1y' instead of 'supply')."},
            {"type": "attachment", "detail": "Document requests enabling Word macros—a notorious malware infection vector."},
            {"type": "urgency", "detail": "Unsolicited bank-change request before a payment deadline requires out-of-band phone verification."},
        ],
        "explanation": "Always verify banking changes via a known phone number from your vendor record—never from contact details inside the suspicious email—and never enable untrusted document macros.",
    },
    {
        "id": 11,
        "is_phishing": False,
        "difficulty": "advanced",
        "sender_name": "Campus Cyber Club",
        "sender_email": "events@cyberclub.campus.example",
        "subject": "RSVP Confirmation: Saturday Ethical Hacking Workshop",
        "date": "Sat, 09:00 AM",
        "attachment": "Workshop_Agenda.pdf",
        "url_preview": None,
        "body": "Hi Alex,\n\nYour seat for Saturday's Ethical Hacking Awareness Workshop (Room B-204, 10:00 AM) is confirmed. Bring a laptop if you'd like to follow along on our offline sandbox lab. No pre-registration fees or external logins are required.\n\nSee you there,\nCyber Club Organizers",
        "red_flags": [],
        "explanation": "Consistent with an event the learner expects, clean campus subdomain, normal PDF agenda, no pressure tactics, and no request for credentials or payments.",
    },
    {
        "id": 12,
        "is_phishing": True,
        "difficulty": "advanced",
        "sender_name": "DocuSign Review Team",
        "sender_email": "noreply@docusign-contract-review.example",
        "subject": "Revised NDA Requires Your Electronic Signature Today",
        "date": "Sat, 05:12 PM",
        "attachment": None,
        "url_preview": "https://doc-sign-preview.secure-docs-cloud.example/sso?email=alex",
        "body": "You have received an encrypted legal agreement requiring your immediate signature. Click below and enter your corporate Single Sign-On credentials to unlock the preview.",
        "red_flags": [
            {"type": "sender", "detail": "Domain 'docusign-contract-review.example' impersonates DocuSign."},
            {"type": "url", "detail": "Actual host 'secure-docs-cloud.example' asks for SSO credentials to preview an unsolicited legal doc."},
            {"type": "urgency", "detail": "Weekend timing + legal urgency pressures hasty clicks without verifying with legal/sender."},
        ],
        "explanation": "Fake e-signature notifications exploit trust in legal workflows to harvest SSO credentials. Confirm unexpected document requests directly with the sender.",
    },
]


def get_public_scenarios() -> list[dict]:
    """Return scenarios without revealing answers so users can actively inspect them."""
    return [
        {
            "id": s["id"],
            "difficulty": s["difficulty"],
            "sender_name": s["sender_name"],
            "sender_email": s["sender_email"],
            "subject": s["subject"],
            "date": s["date"],
            "attachment": s["attachment"],
            "url_preview": s["url_preview"],
            "body": s["body"],
        }
        for s in PHISHING_SCENARIOS
    ]


def evaluate_phishing_submission(answers: dict[int, bool]) -> dict:
    """Grade user phishing classifications and return explanations + red flags."""
    results = []
    correct_count = 0
    for s in PHISHING_SCENARIOS:
        user_choice = answers.get(s["id"])
        is_correct = (user_choice is not None) and (bool(user_choice) == s["is_phishing"])
        if is_correct:
            correct_count += 1
        results.append({
            "id": s["id"],
            "subject": s["subject"],
            "user_flagged_phishing": bool(user_choice) if user_choice is not None else None,
            "actual_is_phishing": s["is_phishing"],
            "is_correct": is_correct,
            "red_flags": s["red_flags"],
            "explanation": s["explanation"],
        })

    total = len(PHISHING_SCENARIOS)
    score_percent = round((correct_count / total) * 100, 1) if total else 0.0
    return {
        "total": total,
        "correct": correct_count,
        "score_percent": score_percent,
        "results": results,
    }

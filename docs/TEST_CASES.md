# ETHICALHACK LAB — Test Cases & Verification Matrix

| ID | Module / Area | Scenario | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-01 | Health | `GET /api/health` | Returns HTTP `200` with `status: "ok"` | Automated |
| TC-02 | Auth | Register with weak password (`abc`) | Rejected with HTTP `400` and clear message | Automated |
| TC-03 | Auth | Register valid new user | HTTP `201`, role forced to `user`, password hashed with `scrypt` in SQLite | Automated |
| TC-04 | Auth | Duplicate email registration | HTTP `409` conflict | Automated |
| TC-05 | Auth | Login invalid credentials | HTTP `401`, no session cookie issued | Automated |
| TC-06 | Auth | Login valid user & `/me` & logout | Session persists on `/me`, clears on `/logout` | Automated |
| TC-07 | Security / RBAC | Unauthenticated user calls `/api/dashboard` | HTTP `401` Authentication required | Automated |
| TC-08 | Security / RBAC | Standard user calls `/api/admin/stats` | HTTP `403` Access denied | Automated |
| TC-09 | Security / RBAC | Standard user tries `POST /api/admin/questions` | HTTP `403` Access denied | Automated |
| TC-10 | Brute-Force Lab | Weak mode with `summer2026` | Matches inside predefined 34-word list with attempt counter & explanation | Automated |
| TC-11 | Brute-Force Lab | Strong mode with `Cedar-Lantern-Orbit-83!` | Bounded math simulation; returns entropy bits, search space, & comparison curve | Automated |
| TC-12 | Phishing Lab | Fetch scenarios | Returns 12 fictional scenarios WITHOUT exposing `is_phishing` answer keys | Automated |
| TC-13 | Phishing Lab | Submit classifications | Server grades accurately, returns explanations & red flags, saves history | Automated |
| TC-14 | SQLi Lab | Payload `' OR '1'='1` | Vulnerable query exposes fictional sandbox rows; parameterized returns `0` rows | Automated |
| TC-15 | SQLi Isolation | Payload `; DROP TABLE lab_accounts; --` | Main DB intact; sandbox DB read-only so no modification occurs | Automated |
| TC-16 | Network Lab | Scan `dev-db` with firewall off vs on | High-risk open ports (`21, 23, 3306`) become `filtered` when firewall hardened | Automated |
| TC-17 | Malware Lab | Mark Malware Awareness complete | Records completion and unlocks `malware_defender` badge | Automated |
| TC-18 | Quiz | Fetch Beginner / Intermediate / Advanced | >= 10 questions per level returned WITHOUT `correct_index` | Automated |
| TC-19 | Quiz | Submit quiz answers | Accurate percentage calculated server-side, explanations returned, badge awarded | Automated |
| TC-20 | Learning Center | Fetch & complete topic | 11 topics returned; completing awards XP and updates progress | Automated |
| TC-21 | Admin CRUD | Admin creates, edits, deletes quiz question | Full lifecycle succeeds (HTTP `201`, `200`, `200`) | Automated |
| TC-22 | Responsive UI | Resize viewport (375px, 768px, 1440px) | Mobile drawer works, cards stack cleanly, no horizontal overflow | Manual / Visual |

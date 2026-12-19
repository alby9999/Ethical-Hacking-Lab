"""Authentication, password hashing, and strict input validation helpers."""

import re
from werkzeug.security import check_password_hash, generate_password_hash

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
USERNAME_REGEX = re.compile(r"^[A-Za-z0-9_.-]{3,32}$")
VALID_LEVELS = {"beginner", "intermediate", "advanced"}
VALID_AVATAR_COLORS = {"#06b6d4", "#3b82f6", "#8b5cf6", "#10b981", "#f59e0b", "#ec4899"}


def hash_password(plain_password: str) -> str:
    """Hash a password using Werkzeug's salted PBKDF2-SHA256 / scrypt implementation."""
    return generate_password_hash(plain_password, method="scrypt")


def verify_password(password_hash: str, plain_password: str) -> bool:
    if not password_hash or not plain_password:
        return False
    return check_password_hash(password_hash, plain_password)


def validate_email(email: str) -> bool:
    return bool(email and len(email) <= 120 and EMAIL_REGEX.match(email.strip()))


def validate_username(username: str) -> bool:
    return bool(username and USERNAME_REGEX.match(username.strip()))


def validate_password_strength(password: str) -> tuple[bool, str]:
    if not password or len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if len(password) > 128:
        return False, "Password must be 128 characters or fewer."
    if not any(c.islower() for c in password):
        return False, "Password must include at least one lowercase letter."
    if not any(c.isupper() for c in password):
        return False, "Password must include at least one uppercase letter."
    if not any(c.isdigit() for c in password):
        return False, "Password must include at least one number."
    return True, ""


def sanitize_text(value: str, max_length: int = 200) -> str:
    if not isinstance(value, str):
        return ""
    cleaned = value.replace("\x00", "").strip()
    return cleaned[:max_length]


def serialize_user(row) -> dict:
    """Never expose password_hash or internal secrets."""
    return {
        "id": row["id"],
        "username": row["username"],
        "email": row["email"],
        "full_name": row["full_name"],
        "role": row["role"],
        "experience_level": row["experience_level"],
        "avatar_color": row["avatar_color"],
        "bio": row["bio"],
        "created_at": row["created_at"],
        "last_login_at": row["last_login_at"],
    }


import hashlib
import secrets
from typing import Dict, Optional


class AuthenticationError(Exception):
    """Raised when user authentication fails."""


class UserManager:
    """Manage basic user registration and authentication."""

    def __init__(self):
        self.users: Dict[str, dict] = {}

    def register_user(
        self, username: str, password: str, email: str
    ) -> dict:
        username = username.strip().lower()
        email = email.strip().lower()

        if not username or not password or not email:
            raise ValueError("All fields are required.")

        if username in self.users:
            raise ValueError("Username already exists.")

        salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            200_000
        ).hex()

        user = {
            "username": username,
            "email": email,
            "salt": salt,
            "password_hash": password_hash
        }

        self.users[username] = user

        return {
            "username": username,
            "email": email
        }

    def authenticate_user(
        self, username: str, password: str
    ) -> bool:
        username = username.strip().lower()
        user = self.users.get(username)

        if not user:
            return False

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            user["salt"].encode("utf-8"),
            200_000
        ).hex()

        return secrets.compare_digest(
            password_hash,
            user["password_hash"]
        )

    def get_user(self, username: str) -> Optional[dict]:
        username = username.strip().lower()
        user = self.users.get(username)

        if not user:
            return None

        return {
            "username": user["username"],
            "email": user["email"]
        }

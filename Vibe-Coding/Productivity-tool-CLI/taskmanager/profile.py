
from dataclasses import dataclass


@dataclass
class UserProfile:
    """Represent basic user profile information."""

    username: str
    email: str
    full_name: str = ""
    bio: str = ""

    def update_email(self, new_email: str) -> None:
        """Update the user's email address."""

        new_email = new_email.strip()

        if not new_email or "@" not in new_email:
            raise ValueError("Please provide a valid email address.")

        self.email = new_email

    def update_bio(self, new_bio: str) -> None:
        """Update the user's profile biography."""

        self.bio = new_bio.strip()

    def display(self) -> str:
        """Return formatted profile information."""

        return (
            f"Username: {self.username}\n"
            f"Full Name: {self.full_name}\n"
            f"Email: {self.email}\n"
            f"Bio: {self.bio}"
        )

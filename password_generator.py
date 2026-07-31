import secrets
import string
from ai_assistant import ask_ai


class PasswordGenerator:

    def __init__(self):
        self.uppercase = string.ascii_uppercase
        self.lowercase = string.ascii_lowercase
        self.numbers = string.digits
        self.symbols = "!@#$%^&*()-_=+[]{}<>?"

    # ---------------------------------

    def generate_password(
        self,
        length=16,
        uppercase=True,
        lowercase=True,
        numbers=True,
        symbols=True
    ):

        characters = ""

        if uppercase:
            characters += self.uppercase

        if lowercase:
            characters += self.lowercase

        if numbers:
            characters += self.numbers

        if symbols:
            characters += self.symbols

        if not characters:
            raise ValueError("Please select at least one character type.")

        password = "".join(
            secrets.choice(characters)
            for _ in range(length)
        )

        return password

    # ---------------------------------

    def memorable_password(self):

        words = [
            "Tiger",
            "River",
            "Falcon",
            "Galaxy",
            "Shadow",
            "Rocket",
            "Mountain",
            "Ocean",
            "Forest",
            "Phoenix"
        ]

        password = (
            secrets.choice(words)
            + "@"
            + secrets.choice(words)
            + str(secrets.randbelow(100))
        )

        return password

    # ---------------------------------

    def ai_password(self, purpose):

        prompt = f"""
Generate one strong password for a {purpose} account.

Rules:
- 16-20 characters
- Include uppercase
- Include lowercase
- Include numbers
- Include symbols
- Return only the password.
"""

        return ask_ai(prompt)
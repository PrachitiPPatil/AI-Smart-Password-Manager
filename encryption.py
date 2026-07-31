from cryptography.fernet import Fernet
import os
from config import SECRET_KEY_FILE


class Encryption:

    def __init__(self):
        if not os.path.exists(SECRET_KEY_FILE):
            self.generate_key()

        self.load_key()

    def generate_key(self):
        key = Fernet.generate_key()

        os.makedirs(os.path.dirname(SECRET_KEY_FILE), exist_ok=True)

        with open(SECRET_KEY_FILE, "wb") as file:
            file.write(key)

    def load_key(self):
        with open(SECRET_KEY_FILE, "rb") as file:
            key = file.read()

        self.cipher = Fernet(key)

    def encrypt(self, text):
        return self.cipher.encrypt(text.encode()).decode()

    def decrypt(self, encrypted_text):
        return self.cipher.decrypt(encrypted_text.encode()).decode()
import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "AI Smart Password Manager"

DATABASE_NAME = "database/passwords.db"

SECRET_KEY_FILE = "keys/secret.key"

PASSWORD_LENGTH = 16

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

BASE_URL = "https://openrouter.ai/api/v1"

MODEL = "poolside/laguna-m.1:free"
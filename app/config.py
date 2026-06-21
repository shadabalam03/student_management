from dotenv import load_dotenv
from pathlib import Path
import os

# Load .env from the app/ directory (where the .env file lives)
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-key-student-management-api-2026")

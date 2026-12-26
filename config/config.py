import os
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables from the project's .env file
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

# Application configuration
BASE_URL = os.getenv("BASE_URL")

# Let's make the database location configurable
DATABASE_PATH = Path(os.getenv("DATABASE_PATH"))

# Test credentials
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


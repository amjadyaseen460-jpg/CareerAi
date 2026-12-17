from pathlib import Path
import os
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
DATA_DIR = ROOT / "data"
UPLOAD_DIR = ROOT / "uploads"
REPORT_DIR = ROOT / "reports"
DB_PATH = DATA_DIR / "careerai.db"
MAX_UPLOAD_MB = 10
ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID", "").strip()
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY", "").strip()
JSEARCH_API_KEY = os.getenv("JSEARCH_API_KEY", "").strip()

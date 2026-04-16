
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "data" / "output"
DASHBOARD_DIR = BASE_DIR / "dashboard"
DASHBOARD_DATA_DIR = DASHBOARD_DIR / "data"

for folder in [RAW_DIR, PROCESSED_DIR, OUTPUT_DIR, DASHBOARD_DATA_DIR]:
    folder.mkdir(parents=True, exist_ok=True)

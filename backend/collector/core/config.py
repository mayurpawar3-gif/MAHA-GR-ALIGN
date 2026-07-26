from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATASET_DIR = PROJECT_ROOT / "datasets" / "MGKC"

RAW_DIR = DATASET_DIR / "raw"

CATALOG_DIR = DATASET_DIR / "metadata"

DOWNLOAD_DIR = RAW_DIR

PORTAL_URL = "https://education.maharashtra.gov.in/GR_E.php"

HEADLESS = False

TIMEOUT = 20
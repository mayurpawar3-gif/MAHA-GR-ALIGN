from pathlib import Path

# ----------------------------
# Project Paths
# ----------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATASET_DIR = PROJECT_ROOT / "datasets" / "MGKC"

RAW_DATASET = DATASET_DIR / "raw"

METADATA_DIR = DATASET_DIR / "metadata"

LOG_DIR = PROJECT_ROOT / "backend" / "collector" / "logs"

REPORT_DIR = PROJECT_ROOT / "backend" / "collector" / "reports"

# ----------------------------
# Browser
# ----------------------------

HEADLESS = False

WINDOW_MAXIMIZED = True

PAGE_LOAD_TIMEOUT = 30

WAIT_TIME = 20

# ----------------------------
# Download
# ----------------------------

DOWNLOAD_TIMEOUT = 60

DOWNLOAD_RETRY = 3

DOWNLOAD_DELAY = 1

# ----------------------------
# Collector
# ----------------------------

DEFAULT_LIMIT = 20

SKIP_EXISTING = True
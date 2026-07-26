from pathlib import Path
import shutil

print("=" * 65)
print("Creating MGKC Collector V2")
print("=" * 65)

ROOT = Path("backend") / "collector"

# -------------------------------------------------------
# Delete old collector
# -------------------------------------------------------

if ROOT.exists():
    print("\nRemoving old collector...\n")
    shutil.rmtree(ROOT)

# -------------------------------------------------------
# Folder Structure
# -------------------------------------------------------

folders = [
    "collectors",
    "core",
    "config",
    "logs",
    "reports",
]

for folder in folders:
    (ROOT / folder).mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------
# Root Files
# -------------------------------------------------------

root_files = [
    "main.py",
    "README.md",
    "requirements.txt",
]

for file in root_files:
    (ROOT / file).touch(exist_ok=True)

# -------------------------------------------------------
# Config
# -------------------------------------------------------

config_files = [
    "__init__.py",
    "departments.py",
    "settings.py",
]

for file in config_files:
    (ROOT / "config" / file).touch(exist_ok=True)

# -------------------------------------------------------
# Core
# -------------------------------------------------------

core_files = [
    "__init__.py",
    "browser.py",
    "downloader.py",
    "logger.py",
    "utils.py",
]

for file in core_files:
    (ROOT / "core" / file).touch(exist_ok=True)

# -------------------------------------------------------
# Collectors
# -------------------------------------------------------

collector_files = [
    "__init__.py",
    "base.py",
    "generic.py",
    "portal.py",
]

for file in collector_files:
    (ROOT / "collectors" / file).touch(exist_ok=True)

# -------------------------------------------------------
# Git Keep
# -------------------------------------------------------

(ROOT / "logs" / ".gitkeep").touch(exist_ok=True)
(ROOT / "reports" / ".gitkeep").touch(exist_ok=True)

print("\nCollector V2 created successfully!\n")
print(ROOT.resolve())

print("\nFolder Layout:\n")

print("""
collector/
│
├── main.py
├── README.md
├── requirements.txt
│
├── config/
│     ├── __init__.py
│     ├── departments.py
│     └── settings.py
│
├── core/
│     ├── __init__.py
│     ├── browser.py
│     ├── downloader.py
│     ├── logger.py
│     └── utils.py
│
├── collectors/
│     ├── __init__.py
│     ├── base.py
│     ├── generic.py
│     └── portal.py
│
├── logs/
└── reports/
""")

print("=" * 65)
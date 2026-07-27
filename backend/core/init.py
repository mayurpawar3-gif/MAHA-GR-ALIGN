import json
import csv

from pathlib import Path

from .config import DATASET, FOLDERS, DEPARTMENTS


def initialize_dataset():

    print("\nInitializing MGKC...\n")

    DATASET.mkdir(parents=True, exist_ok=True)

    for folder in FOLDERS:
        (DATASET / folder).mkdir(exist_ok=True)

    raw = DATASET / "raw"

    for dept in DEPARTMENTS:
        (raw / dept).mkdir(parents=True, exist_ok=True)

    # README
    readme = DATASET / "README.md"

    if not readme.exists():
        readme.write_text("# Maharashtra Government Knowledge Corpus\n")

    # Catalog CSV
    csv_path = DATASET / "catalog" / "master_catalog.csv"

    with open(csv_path, "w", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        writer.writerow([
            "document_id",
            "department",
            "title",
            "year",
            "status",
            "source_url",
        ])

    # Statistics

    stats = DATASET / "statistics" / "statistics.json"

    stats.write_text(json.dumps({

        "documents":0,
        "departments":len(DEPARTMENTS),
        "knowledge_objects":0

    },indent=4))

    print("Dataset Initialized Successfully.\n")
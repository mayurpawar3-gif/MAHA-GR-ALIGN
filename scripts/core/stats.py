import json

from .config import DATASET


def show_statistics():

    stats = DATASET / "statistics" / "statistics.json"

    if not stats.exists():

        print("Dataset not initialized.")

        return

    data = json.loads(stats.read_text())

    print()

    print("="*50)

    print("MGKC Statistics")

    print("="*50)

    for k,v in data.items():

        print(f"{k:25} : {v}")

    print()
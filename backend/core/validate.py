from .config import DATASET, FOLDERS


def validate_dataset():

    print()

    print("Validation Report\n")

    for folder in FOLDERS:

        path = DATASET / folder

        if path.exists():

            print(f"[OK] {folder}")

        else:

            print(f"[Missing] {folder}")

    print()
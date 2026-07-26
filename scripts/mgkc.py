"""
=========================================================
MGKC Dataset Manager
Maharashtra Government Knowledge Corpus

MAHA-GR-ALIGN
=========================================================
"""

import argparse

from core.init import initialize_dataset
from core.stats import show_statistics
from core.validate import validate_dataset
from utils.banner import banner


def main():
    banner()

    parser = argparse.ArgumentParser(
        prog="MGKC",
        description="MGKC Dataset Manager"
    )

    sub = parser.add_subparsers(dest="command")

    sub.add_parser("init", help="Initialize MGKC Dataset")
    sub.add_parser("stats", help="Show Dataset Statistics")
    sub.add_parser("validate", help="Validate Dataset")

    args = parser.parse_args()

    if args.command == "init":
        initialize_dataset()

    elif args.command == "stats":
        show_statistics()

    elif args.command == "validate":
        validate_dataset()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
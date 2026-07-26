from core.browser import Browser
from config.departments import DEPARTMENTS

from collectors.registry import COLLECTOR_MAP
from collectors.generic import GenericCollector


def main():

    print("=" * 80)
    print("MAHA-GR-ALIGN COLLECTOR")
    print("=" * 80)

    browser = Browser()
    browser.start()

    completed = 0
    failed = 0

    for department in DEPARTMENTS:

        if not department["enabled"]:
            continue

        print("\n" + "=" * 80)
        print(f"Department : {department['name']}")
        print("=" * 80)

        try:

            collector_class = COLLECTOR_MAP.get(
                department["collector"],
                GenericCollector
            )

            collector = collector_class(browser, department)

            collector.run()

            completed += 1

        except Exception as e:

            failed += 1

            print(f"\n❌ Failed : {department['name']}")
            print(e)

            continue

    browser.close()

    print("\n" + "=" * 80)
    print("COLLECTION FINISHED")
    print("=" * 80)
    print(f"Completed : {completed}")
    print(f"Failed    : {failed}")


if __name__ == "__main__":
    main()
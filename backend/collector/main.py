from core.logger import logger
from core.config import PORTAL_URL

from collectors.portal import Portal
from collectors.department import DepartmentCollector
from collectors.scraper import GRScraper

from config.departments import DEPARTMENTS, MAX_PER_DEPARTMENT


def main():

    logger.info("=" * 60)
    logger.info("MGKC COLLECTOR")
    logger.info("=" * 60)

    portal = Portal()

    logger.info("Starting Chrome...")
    portal.start()

    logger.success("Chrome Started")

    logger.info("Opening Portal...")
    portal.open(PORTAL_URL)

    logger.success("Portal Opened Successfully")

    collector = DepartmentCollector(portal.driver)

    scraper = GRScraper(portal.driver)

    print("\n")

    # -----------------------------
    # Loop over all departments
    # -----------------------------

    for index, department in enumerate(DEPARTMENTS, start=1):

        print("=" * 70)
        print(f"[{index}/{len(DEPARTMENTS)}] {department}")
        print("=" * 70)

        logger.info(f"Selecting Department : {department}")

        collector.select_department(department)

        logger.success("Department Selected")

        scraper.scrape_department(
            department_name=department,
            limit=MAX_PER_DEPARTMENT
        )

    logger.success("ALL DEPARTMENTS COMPLETED")

    input("\nPress ENTER to close...")

    portal.stop()


if __name__ == "__main__":
    main()
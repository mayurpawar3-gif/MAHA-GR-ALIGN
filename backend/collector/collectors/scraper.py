from selenium.webdriver.common.by import By
import requests
import time
from pathlib import Path


class GRScraper:

    def __init__(self, driver):

        self.driver = driver

    def scrape_department(self, department_name, limit=20):

        folder = (
            Path("datasets")
            / "MGKC"
            / "raw"
            / department_name.replace(" ", "_").replace("&", "and")
        )

        folder.mkdir(parents=True, exist_ok=True)

        print("\n" + "=" * 70)
        print(f"Department : {department_name}")
        print("=" * 70)

        rows = self.driver.find_elements(
            By.CSS_SELECTOR,
            "table tbody tr"
        )

        print(f"Rows Found : {len(rows)}")

        rows = rows[:limit]

        print(f"Downloading : {len(rows)} PDFs\n")

        for index, row in enumerate(rows, start=1):

            try:

                cols = row.find_elements(By.TAG_NAME, "td")

                title = cols[1].text.strip()

                reference = cols[2].text.strip()

                date = cols[3].text.strip()

                pdf = row.find_element(
                    By.CSS_SELECTOR,
                    "a[href$='.pdf']"
                )

                pdf_url = pdf.get_attribute("href")

                filename = pdf_url.split("/")[-1]

                print(
                    f"[{index}/{len(rows)}] {filename}"
                )

                self.download(
                    pdf_url,
                    folder / filename
                )

                time.sleep(1)

            except Exception as e:

                print("Skipped :", e)

        print("\nCompleted :", department_name)

    def download(self, url, path):

        if path.exists():

            print("Already Downloaded")

            return

        for attempt in range(3):

            try:

                r = requests.get(
                    url,
                    timeout=60
                )

                if r.status_code == 200:

                    with open(path, "wb") as f:

                        f.write(r.content)

                    print("Saved :", path.name)

                    return

            except Exception:

                time.sleep(2)

        print("Failed :", url)
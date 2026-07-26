from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from collectors.base import BaseCollector
from core.downloader import Downloader


class GenericCollector(BaseCollector):

    def __init__(self, browser, config):

        super().__init__(browser, config)

        self.downloader = Downloader()

    def run(self):

        print("\n" + "=" * 70)
        print(f"Department : {self.config['name']}")
        print("=" * 70)

        # Open department portal
        self.browser.open(self.config["url"])

        wait = WebDriverWait(self.driver, 20)

        try:

            wait.until(
                EC.presence_of_element_located(
                    (By.TAG_NAME, "table")
                )
            )

        except Exception:

            print("Could not locate table.")

            return

        rows = self.driver.find_elements(
            By.CSS_SELECTOR,
            "table tbody tr"
        )

        print(f"Rows Found : {len(rows)}")

        rows = rows[: self.config["limit"]]

        downloaded = 0

        for index, row in enumerate(rows, start=1):

            try:

                cols = row.find_elements(By.TAG_NAME, "td")

                title = cols[1].text.strip() if len(cols) > 1 else ""

                date = cols[3].text.strip() if len(cols) > 3 else ""

                pdf = row.find_element(
                    By.CSS_SELECTOR,
                    "a[href$='.pdf']"
                )

                pdf_url = pdf.get_attribute("href")

                print(
                    f"[{index}/{len(rows)}] {title}"
                )

                self.downloader.download(
                    pdf_url,
                    self.config["folder"]
                )

                downloaded += 1

            except Exception as e:

                print(f"Skipped row : {e}")

        print("\nCompleted")
        print(f"Downloaded : {downloaded}")
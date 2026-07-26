from selenium.webdriver.common.by import By
from time import sleep

from collectors.base import BaseCollector


class WordpressCollector(BaseCollector):

    def run(self):

        print("\n" + "=" * 70)
        print(self.name)
        print("=" * 70)

        self.driver.get(self.url)

        sleep(4)

        pdfs = []

        links = self.driver.find_elements(By.TAG_NAME, "a")

        for link in links:

            href = link.get_attribute("href")

            if not href:
                continue

            href = href.lower()

            if ".pdf" in href:

                if href not in pdfs:
                    pdfs.append(href)

        print(f"Found {len(pdfs)} PDFs")

        downloaded = 0

        for pdf in pdfs:

            if downloaded >= self.limit:
                break

            self.download_pdf(pdf)

            downloaded += 1

        print(f"\nDownloaded {downloaded} PDFs")
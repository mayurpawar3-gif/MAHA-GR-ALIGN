from selenium.webdriver.common.by import By
from time import sleep

from collectors.base import BaseCollector


class HigherCollector(BaseCollector):

    def run(self):

        print("=" * 70)
        print("Higher & Technical Education")
        print("=" * 70)

        self.browser.open(self.url)

        sleep(4)

        links = self.driver.find_elements(By.TAG_NAME, "a")

        pdf_links = []

        for link in links:

            href = link.get_attribute("href")

            if href is None:
                continue

            # Direct PDF
            if href.lower().endswith(".pdf"):

                if href not in pdf_links:
                    pdf_links.append(href)

        print(f"\nFound {len(pdf_links)} PDFs\n")

        for i, pdf in enumerate(pdf_links):

            if i >= self.limit:
                break

            self.download_pdf(pdf)
from pathlib import Path
import requests
import urllib3

urllib3.disable_warnings()


class BaseCollector:

    def __init__(self, browser, config):

        self.browser = browser
        self.driver = browser.driver
        self.config = config

        self.name = config["name"]
        self.url = config["url"]
        self.limit = config["limit"]

        self.output = (
            Path("datasets")
            / "MGKC"
            / "raw"
            / config["folder"]
        )

        self.output.mkdir(
            parents=True,
            exist_ok=True
        )

    def download_pdf(self, pdf_url):

        filename = pdf_url.split("/")[-1]

        save_path = self.output / filename

        if save_path.exists():

            print("✓ Already Exists :", filename)

            return

        try:

            response = requests.get(
                pdf_url,
                timeout=60,
                verify=False
            )

            with open(save_path, "wb") as f:
                f.write(response.content)

            print("✓ Downloaded :", filename)

        except Exception as e:

            print("✗ Failed :", e)
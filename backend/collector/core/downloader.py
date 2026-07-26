import time
import requests
from pathlib import Path

from config.settings import (
    DOWNLOAD_DELAY,
    DOWNLOAD_RETRY,
    DOWNLOAD_TIMEOUT,
    RAW_DATASET,
)


class Downloader:

    def __init__(self):

        RAW_DATASET.mkdir(parents=True, exist_ok=True)

    def download(self, url, department_folder):

        folder = RAW_DATASET / department_folder

        folder.mkdir(parents=True, exist_ok=True)

        filename = url.split("/")[-1]

        filepath = folder / filename

        if filepath.exists():

            print(f"✓ Already exists : {filename}")

            return filepath

        for attempt in range(DOWNLOAD_RETRY):

            try:

                response = requests.get(
                    url,
                    timeout=DOWNLOAD_TIMEOUT,
                )

                if response.status_code == 200:

                    with open(filepath, "wb") as f:
                        f.write(response.content)

                    print(f"✓ Downloaded : {filename}")

                    time.sleep(DOWNLOAD_DELAY)

                    return filepath

            except Exception as e:

                print(
                    f"Retry {attempt+1}/{DOWNLOAD_RETRY} : {e}"
                )

        print(f"✗ Failed : {filename}")

        return None
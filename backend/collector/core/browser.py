from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.settings import (
    HEADLESS,
    WINDOW_MAXIMIZED,
    PAGE_LOAD_TIMEOUT,
)


class Browser:

    def __init__(self):

        self.driver = None

    def start(self):

        options = Options()

        if HEADLESS:
            options.add_argument("--headless=new")

        if WINDOW_MAXIMIZED:
            options.add_argument("--start-maximized")

        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")

        # Selenium Manager automatically handles ChromeDriver
        self.driver = webdriver.Chrome(options=options)

        self.driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

        return self.driver

    def open(self, url):

        print(f"\nOpening : {url}")

        self.driver.get(url)

    def close(self):

        if self.driver:
            self.driver.quit()
from selenium import webdriver


class Portal:

    def __init__(self):
        self.driver = None

    def start(self):

        options = webdriver.ChromeOptions()

        options.add_argument("--start-maximized")

        # Selenium Manager automatically handles ChromeDriver
        self.driver = webdriver.Chrome(options=options)

    def open(self, url):
        self.driver.get(url)

    def stop(self):
        if self.driver:
            self.driver.quit()
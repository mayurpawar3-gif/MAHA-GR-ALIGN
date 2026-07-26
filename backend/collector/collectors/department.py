from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class DepartmentCollector:

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def get_dropdown(self):

        # Change this locator after inspecting the page
        dropdown = self.wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "select")
            )
        )

        return Select(dropdown)

    def get_departments(self):

        select = self.get_dropdown()

        departments = []

        for option in select.options:

            text = option.text.strip()

            if text:
                departments.append(text)

        return departments

    def select_department(self, department_name):

        select = self.get_dropdown()

        print(f"\nSelecting Department : {department_name}")

        select.select_by_visible_text(department_name)

        time.sleep(2)

        # If the website has a Search button,
        # uncomment and update the locator below.

        """
        search = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "btnSearch")
            )
        )

        search.click()
        """

        time.sleep(3)

        print("Department Loaded")
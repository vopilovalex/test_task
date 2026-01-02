from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class LoginPage:
    def __init__(self, driver):
        self.URL = "https://www.saucedemo.com"
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

        self.wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )

    def login(self, email, password):
        self.driver.find_element(By.ID, "user-name").send_keys(email)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()

    def wait_for_url(self, expected_url):
        self.wait.until(EC.url_to_be(expected_url))

    def get_error_message(self):
        error = self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "h3[data-test='error']")
            )
        )
        return error.text

    def is_inventory_page_opened(self):
        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "inventory_container")
            )
        )
        return True

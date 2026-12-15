from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGIN_URL = "https://login.salesforce.com/?login=1"

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "Login")

    def open(self):
        self.driver.get(self.LOGIN_URL)

    def is_opened(self):
        return self.is_visible(self.USERNAME) and self.is_visible(self.LOGIN_BUTTON)

    def login(self, username, password):
        # Etap 1: username
        self.type(self.USERNAME, username)
        self.click(self.LOGIN_BUTTON)
        # Etap 2: haslo
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
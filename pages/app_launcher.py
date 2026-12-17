from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class AppLauncher(BasePage):
    # Potwierdzone w konsoli: XPath widzi elementy Lightning, CSS nie
    LAUNCHER_BUTTON = (By.XPATH, "//button[@title='App Launcher']")
    SEARCH_INPUT = (By.XPATH, "//input[contains(@placeholder,'Search apps')]")
    OPEN_ATTEMPTS = 3
    PANEL_TIMEOUT = 5

    @staticmethod
    def _app_result(app_name):
        # Dokladna nazwa - nie zlapie "Salesforce Chatter" ani "Sales Console"
        return (By.XPATH, f"//one-app-launcher-menu-item//a[@data-label='{app_name}']")

    def _panel_opened(self):
        try:
            WebDriverWait(self.driver, self.PANEL_TIMEOUT).until(
                lambda d: self._js_visible(self.SEARCH_INPUT[1], False)
            )
            return True
        except TimeoutException:
            return False

    def open(self):
        # Setup Home potrafi sie przeladowac tuz po kliknieciu - wtedy klikamy ponownie
        for _ in range(self.OPEN_ATTEMPTS):
            self.js_click(self.LAUNCHER_BUTTON)
            if self._panel_opened():
                return True
        return False

    def open_app(self, app_name):
        self.js_type(self.SEARCH_INPUT, app_name)
        self.js_click(self._app_result(app_name))
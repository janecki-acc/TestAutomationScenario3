from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AppLauncher(BasePage):
    # Potwierdzone w konsoli: XPath widzi elementy Lightning, CSS nie
    LAUNCHER_BUTTON = (By.XPATH, "//button[@title='App Launcher']")
    SEARCH_INPUT = (By.XPATH, "//input[contains(@placeholder,'Search apps')]")

    @staticmethod
    def _app_result(app_name):
        # Dokladna nazwa - nie zlapie "Salesforce Chatter" ani "Sales Console"
        return (By.XPATH, f"//one-app-launcher-menu-item//a[@data-label='{app_name}']")

    def open(self):
        self.js_click(self.LAUNCHER_BUTTON)
        return self.js_is_visible(self.SEARCH_INPUT)

    def open_app(self, app_name):
        self.js_type(self.SEARCH_INPUT, app_name)
        self.js_click(self._app_result(app_name))

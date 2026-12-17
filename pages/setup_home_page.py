from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class SetupHomePage(BasePage):
    URL_FRAGMENT = "/lightning/setup/SetupOneHome/home"

    def is_opened(self):
        try:
            self.wait_for_url_contains(self.URL_FRAGMENT)
            self.wait_for_page_loaded()
            return True
        except TimeoutException:
            return False
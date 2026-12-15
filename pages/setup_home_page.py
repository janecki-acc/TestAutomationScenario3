from pages.base_page import BasePage


class SetupHomePage(BasePage):
    URL_FRAGMENT = "/lightning/setup/SetupOneHome/home"

    def is_opened(self):
        try:
            self.wait_for_url_contains(self.URL_FRAGMENT)
            return True
        except Exception:
            return False
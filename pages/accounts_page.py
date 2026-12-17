from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AccountsPage(BasePage):
    URL_FRAGMENT = "/lightning/o/Account/"

    ACCOUNTS_TAB = (By.XPATH, "//one-app-nav-bar-item-root[@data-id='Account']//a")
    LIST_VIEW_BUTTON = (By.XPATH, "//button[contains(@title,'Select a List View')]")

    @staticmethod
    def _list_view_option(name):
        return (By.XPATH, f"//*[@role='option']//*[normalize-space()='{name}']")

    @staticmethod
    def _list_view_header(name):
        return f"//h1//*[normalize-space()='{name}']"

    def open(self):
        self.js_click(self.ACCOUNTS_TAB)

    def is_opened(self):
        try:
            self.wait_for_url_contains(self.URL_FRAGMENT)
        except Exception:
            return False
        return self.js_is_visible(self.LIST_VIEW_BUTTON)

    def select_list_view(self, name):
        self.js_click(self.LIST_VIEW_BUTTON)
        self.js_click(self._list_view_option(name))

    def is_list_view_selected(self, name):
        return self.js_text_visible(self._list_view_header(name))
    FIRST_ACCOUNT_LINK = (By.XPATH, "//table[@role='grid']//tbody//th//a")

    def open_first_account(self):
        self.js_click(self.FIRST_ACCOUNT_LINK)

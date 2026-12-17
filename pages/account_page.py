from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AccountPage(BasePage):
    URL_FRAGMENT = "/lightning/r/Account/"

    EDIT_BUTTON = (By.XPATH, "//button[@name='Edit']")
    EDIT_MODAL_HEADER = "//h2[starts-with(normalize-space(),'Edit ')]"

    def is_opened(self):
        try:
            self.wait_for_url_contains(self.URL_FRAGMENT)
        except Exception:
            return False
        return self.js_is_visible(self.EDIT_BUTTON)

    def click_edit(self):
        self.js_click(self.EDIT_BUTTON)

    def is_edit_form_opened(self):
        return self.js_text_visible(self.EDIT_MODAL_HEADER)
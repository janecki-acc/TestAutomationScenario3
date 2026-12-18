from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ContactForm(BasePage):
    FORM_HEADER = (
        By.XPATH,
        "//*[contains(normalize-space(.),'New Contact') "
        "and (self::h2 or self::h1)]"
    )

    def is_opened(self):
        return self.js_is_visible(self.FORM_HEADER)
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AccountPage(BasePage):
    URL_FRAGMENT = "/lightning/r/Account/"

    EDIT_BUTTON = (By.XPATH, "//button[@name='Edit']")
    EDIT_MODAL_HEADER = "//h2[starts-with(normalize-space(),'Edit ')]"

    PARENT_ACCOUNT = (
        By.XPATH,
        "//input[@role='combobox' and @aria-label='Parent Account']"
    )

    PARENT_OPTION = (
        By.XPATH,
        "//lightning-base-combobox-item[@role='option' "
        "and contains(normalize-space(.),'Dickenson plc')]"
    )

    PHONE = (
        By.XPATH,
        "//input[@name='Phone']"
    )

    RATING = (
        By.XPATH,
        "//button[@role='combobox' and @aria-label='Rating']"
    )

    RATING_HOT = (
        By.XPATH,
        "//lightning-base-combobox-item[@role='option' "
        "and normalize-space(.)='Hot']"
    )

    SAVE = (
        By.XPATH,
        "//button[@name='SaveEdit']"
    )

    SUCCESS_TOAST = (
        By.XPATH,
        "//*[contains(@class,'toastMessage') "
        "or contains(@data-key,'success')]"
    )

    def is_opened(self):
        try:
            self.wait_for_url_contains(self.URL_FRAGMENT)
            return True
        except TimeoutException:
            return False

    def click_edit(self):
        self.js_click(self.EDIT_BUTTON)

    def is_edit_form_opened(self):
        return self.js_text_visible(self.EDIT_MODAL_HEADER)

    def select_parent_account(self):
        self.js_type(self.PARENT_ACCOUNT, "Dickenson")
        self.js_click(self.PARENT_OPTION)

    def set_phone(self):
        from selenium.webdriver.common.action_chains import ActionChains
        from selenium.webdriver.common.keys import Keys

        script = """
        const r = document.evaluate(
            "//input[@name='Phone']",
            document,
            null,
            XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,
            null
        );

        for (let i = 0; i < r.snapshotLength; i++) {
            const el = r.snapshotItem(i);

            if (el.getClientRects().length > 0) {
                el.focus();
                return true;
            }
        }

        return false;
        """

        self.wait.until(
            lambda d: d.execute_script(script)
        )

        ActionChains(self.driver) \
            .key_down(Keys.CONTROL) \
            .send_keys("a") \
            .key_up(Keys.CONTROL) \
            .send_keys("123456789") \
            .perform()

    def set_rating(self):
        self.js_click(self.RATING)
        self.js_click(self.RATING_HOT)

    def save(self):
        self.js_click(self.SAVE)

    def is_saved(self):
        return self.js_text_visible(self.SUCCESS_TOAST[1])
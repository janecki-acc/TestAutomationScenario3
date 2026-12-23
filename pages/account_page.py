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
        expected = "Dickenson plc"

        script = """
        const result = document.evaluate(
            "//input[@aria-label='Parent Account']",
            document,
            null,
            XPathResult.FIRST_ORDERED_NODE_TYPE,
            null
        );

        const input = result.singleNodeValue;

        if (!input) return null;

        return {
            value: input.value,
            dataValue: input.getAttribute("data-value")
        };
        """

        current = self.driver.execute_script(script)

        if current and (
            current["value"] == expected
            or current["dataValue"] == expected
        ):
            return

        self.js_type(self.PARENT_ACCOUNT, "Dickenson")
        self.js_click(self.PARENT_OPTION)

    def set_phone(self):
        from selenium.webdriver.common.action_chains import ActionChains
        from selenium.webdriver.common.keys import Keys

        expected = "123456789"

        script = """
            function findPhone(root) {
                for (const el of root.querySelectorAll("*")) {
                    if (
                        el.tagName === "INPUT" &&
                        el.name === "Phone" &&
                        el.getClientRects().length > 0
                    ) {
                        return el;
                    }

                    if (el.shadowRoot) {
                        const found = findPhone(el.shadowRoot);
                        if (found) return found;
                    }
                }

                return null;
            }

            const phone = findPhone(document);

            if (!phone) return null;

            if (arguments[0] === "focus") {
                phone.focus();
                phone.select();
            }

            return phone.value;
        """

        self.wait.until(
            lambda d: d.execute_script(script, "focus") is not None
        )

        for index, character in enumerate(expected):
            ActionChains(self.driver).send_keys(character).perform()

            current = self.driver.execute_script(script, "read")

            active = self.driver.execute_script("""
                let el = document.activeElement;

                while (el?.shadowRoot?.activeElement) {
                    el = el.shadowRoot.activeElement;
                }

                return {
                    tag: el?.tagName,
                    name: el?.getAttribute("name"),
                    value: el?.value
                };
            """)

            print(f"[DEBUG] Active after character {index + 1}: {active}")

            print(f"[STEP 7] Character {index + 1}: {current}")

            assert current == expected[:index + 1], (
                f"Phone typing failed at character {index + 1}: {current}"
            )

        ActionChains(self.driver).send_keys(Keys.TAB).perform()

        actual = self.driver.execute_script(script, "read")

        print(f"[STEP 7] Phone before save: {actual}")

        assert actual == expected, (
            f"Incorrect Phone before save: {actual}"
        )

    def set_rating(self):
        expected = "Hot"

        script = """
        const result = document.evaluate(
            "//button[@role='combobox' and @aria-label='Rating']",
            document,
            null,
            XPathResult.FIRST_ORDERED_NODE_TYPE,
            null
        );

        const button = result.singleNodeValue;

        if (!button) return null;

        return button.getAttribute("data-value")
            || button.innerText.trim();
        """

        current = self.driver.execute_script(script)

        if current == expected:
            return

        self.js_click(self.RATING)
        self.js_click(self.RATING_HOT)

    def save(self):
        self.js_click(self.SAVE)

    def is_saved(self):
        return self.js_text_visible(self.SUCCESS_TOAST[1])
    # Step 8: Verify saved values in Details

    DETAILS_TAB = (
        By.XPATH,
        "//*[@role='tab' and normalize-space(.)='Details']"
    )

    def open_details(self):
        self.js_click(self.DETAILS_TAB)

    def get_detail_value(self, field_name):
        script = """
        const field = arguments[0];

        const xpath =
            "//span[contains(@class,'test-id__field-label') " +
            "and normalize-space(.)='" + field + "']";

        const result = document.evaluate(
            xpath,
            document,
            null,
            XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,
            null
        );

        for (let i = 0; i < result.snapshotLength; i++) {
            const label = result.snapshotItem(i);

            if (label.getClientRects().length === 0) continue;

            const container = label.closest(".test-id__output-root");

            if (!container) continue;

            const value = container.querySelector(
                ".test-id__field-value"
            );

            if (!value) continue;

            return value.innerText.trim();
        }

        return null;
        """

        self.wait.until(
            lambda d: d.execute_script(script, field_name) is not None
        )

        return self.driver.execute_script(script, field_name)

    # Steps 9-10: Related tab and New Contact

    RELATED_TAB = (
        By.XPATH,
        "//a[@role='tab' and @data-label='Related']"
    )

    CONTACTS_SECTION = (
        By.XPATH,
        "//span[@title='Contacts']"
    )

    NEW_CONTACT_BUTTON = (
        By.XPATH,
        "//button[@name='NewContact']"
    )

    def open_related(self):
        self.js_click(self.RELATED_TAB)

    def is_related_opened(self):
        script = """
        const result = document.evaluate(
            "//a[@role='tab' and @data-label='Related']",
            document,
            null,
            XPathResult.FIRST_ORDERED_NODE_TYPE,
            null
        );

        const tab = result.singleNodeValue;

        return tab &&
               tab.getAttribute("aria-selected") === "true";
        """

        return bool(self.driver.execute_script(script))

    def is_contacts_section_visible(self):
        return self.js_is_visible(self.CONTACTS_SECTION)

    def click_new_contact(self):
        self.js_click(self.NEW_CONTACT_BUTTON)

    # Step 12: Open created Contact

    def open_contact(self, contact_name):
        script = """
            const expected = arguments[0];

            function findContact(root) {
                for (const el of root.querySelectorAll("a")) {
                    const text = el.innerText?.trim() || "";

                    if (
                        (text === expected ||
                         text === "Mr. " + expected) &&
                        el.getClientRects().length > 0
                    ) {
                        return el;
                    }
                }

                for (const el of root.querySelectorAll("*")) {
                    if (el.shadowRoot) {
                        const found = findContact(el.shadowRoot);
                        if (found) return found;
                    }
                }

                return null;
            }

            const link = findContact(document);

            if (!link) return false;

            link.click();
            return true;
        """

        self.wait.until(
            lambda d: d.execute_script(script, contact_name)
        )

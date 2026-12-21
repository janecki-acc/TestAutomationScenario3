from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class ContactPage(BasePage):

    URL_FRAGMENT = "/lightning/r/Contact/"

    def is_opened(self, expected_name):
        try:
            self.wait_for_url_contains(self.URL_FRAGMENT)

            script = """
            const r = document.evaluate(
                "//lightning-formatted-name",
                document,
                null,
                XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,
                null
            );

            for (let i = 0; i < r.snapshotLength; i++) {
                const el = r.snapshotItem(i);

                if (el.getClientRects().length > 0) {
                    return el.innerText.trim();
                }
            }

            return null;
            """

            self.wait.until(
                lambda d: expected_name in (
                    d.execute_script(script) or ""
                )
            )

            return True

        except TimeoutException:
            return False
    # Step 13: Verify Contact Details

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
            const value = container?.querySelector(".test-id__field-value");

            if (value) return value.innerText.trim();
        }

        return null;
        """

        self.wait.until(
            lambda d: d.execute_script(script, field_name) is not None
        )

        return self.driver.execute_script(script, field_name)

    # Step 14: Global Search

    def search_contact_globally(self, contact_name):
        from selenium.webdriver.common.keys import Keys
        from selenium.webdriver.common.action_chains import ActionChains
        from selenium.webdriver.support import expected_conditions as EC

        search_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[aria-label='Search']")
            )
        )

        search_button.click()

        focus_script = """
            function findSearch(root) {
                for (const el of root.querySelectorAll("*")) {
                    if (
                        el.tagName === "INPUT" &&
                        el.getAttribute("placeholder") === "Search..." &&
                        el.getClientRects().length > 0
                    ) {
                        return el;
                    }

                    if (el.shadowRoot) {
                        const found = findSearch(el.shadowRoot);
                        if (found) return found;
                    }
                }

                return null;
            }

            const input = findSearch(document);

            if (!input) return false;

            input.focus();

            return input.getRootNode().activeElement === input;
        """

        self.wait.until(
            lambda d: d.execute_script(focus_script)
        )

        ActionChains(self.driver) \
            .key_down(Keys.CONTROL) \
            .send_keys("a") \
            .key_up(Keys.CONTROL) \
            .send_keys(contact_name) \
            .send_keys(Keys.ENTER) \
            .perform()

        result_locator = (
            By.XPATH,
            "//a[@data-refid='recordId' and normalize-space(.)=" +
            self._xpath_literal(contact_name) + "]"
        )

        result = self.wait.until(
            EC.visibility_of_element_located(result_locator)
        )

        return result.get_attribute("href")

    @staticmethod
    def _xpath_literal(value):
        if "'" not in value:
            return "'" + value + "'"
        if '"' not in value:
            return '"' + value + '"'
        raise ValueError("Contact name contains unsupported quotes")

    # Step 15: Log Out

    def logout(self):
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.by import By

        profile_button = (
            By.XPATH,
            "//button[normalize-space(.)='View profile']"
        )

        logout_link = (
            By.CSS_SELECTOR,
            "a[href='/secur/logout.jsp']"
        )

        self.wait.until(
            EC.element_to_be_clickable(profile_button)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(logout_link)
        ).click()

        self.wait.until(
            lambda d: (
                "login.salesforce.com" in d.current_url
                or "/login" in d.current_url.lower()
                or "/secur/logout.jsp" in d.current_url
            )
        )

        return True

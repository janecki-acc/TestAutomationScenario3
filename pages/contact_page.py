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

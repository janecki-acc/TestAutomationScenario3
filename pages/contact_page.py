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
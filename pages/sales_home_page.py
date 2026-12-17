from selenium.common.exceptions import TimeoutException, WebDriverException

from pages.base_page import BasePage

# Nazwa aplikacji z naglowka: <h1 class="appName ..."><span title="NAZWA">
# Odczyt w jednym wywolaniu JS (Lightning przerysowuje elementy)
_JS_APP_NAME = """
const r = document.evaluate("//h1[contains(@class,'appName')]//span[@title]",
                            document, null, 7, null);
for (let i = 0; i < r.snapshotLength; i++) {
    const el = r.snapshotItem(i);
    if (el.offsetParent !== null) { return el.getAttribute('title'); }
}
return null;
"""


class SalesHomePage(BasePage):
    URL_FRAGMENT = "/lightning/page/home"
    EXPECTED_APP = "Sales"

    def get_app_name(self):
        try:
            return self.driver.execute_script(_JS_APP_NAME)
        except WebDriverException:
            return None

    def is_opened(self):
        try:
            self.wait_for_url_contains(self.URL_FRAGMENT)
            self.wait.until(lambda d: self.get_app_name() == self.EXPECTED_APP)
            return True
        except TimeoutException:
            return False
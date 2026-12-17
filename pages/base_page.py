from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Szuka po XPath, sprawdza widocznosc i klika w JEDNYM wywolaniu w przegladarce
# (Lightning przerysowuje elementy miedzy osobnymi poleceniami Selenium).
_JS_FIND_VISIBLE = """
const r = document.evaluate(arguments[0], document, null, 7, null);
for (let i = 0; i < r.snapshotLength; i++) {
    const el = r.snapshotItem(i);
    if (el.getClientRects().length > 0 && getComputedStyle(el).visibility !== "hidden") {
        if (arguments[1]) { el.click(); }
        return true;
    }
}
return false;
"""


class BasePage:
    TIMEOUT = 20
    RETRIES = 3

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, self.TIMEOUT, ignored_exceptions=[StaleElementReferenceException]
        )

    # --- Lightning: atomowe operacje w JS (lokator musi byc XPath) ---
    def _js_visible(self, xpath, click):
        try:
            return self.driver.execute_script(_JS_FIND_VISIBLE, xpath, click)
        except WebDriverException:
            return False

    def js_click(self, locator):
        try:
            self.wait.until(lambda d: self._js_visible(locator[1], True))
        except TimeoutException:
            raise TimeoutException(
                f"Brak widocznego elementu: {locator[1]} | strona: {self.current_path()}"
            ) from None

    def js_is_visible(self, locator):
        try:
            self.wait.until(lambda d: self._js_visible(locator[1], False))
            return True
        except TimeoutException:
            return False

    # --- klasyczne operacje Selenium (strona logowania, wpisywanie tekstu) ---
    @staticmethod
    def _first_visible(locator):
        def condition(driver):
            for element in driver.find_elements(*locator):
                try:
                    if element.is_displayed() and element.is_enabled():
                        return element
                except WebDriverException:
                    continue
            return False
        return condition

    def find_visible(self, locator):
        try:
            return self.wait.until(self._first_visible(locator))
        except TimeoutException:
            raise TimeoutException(
                f"Brak widocznego elementu: {locator[1]} | strona: {self.current_path()}"
            ) from None

    def click(self, locator):
        for attempt in range(self.RETRIES):
            try:
                self.find_visible(locator).click()
                return
            except WebDriverException:
                if attempt == self.RETRIES - 1:
                    raise

    def type(self, locator, text):
        for attempt in range(self.RETRIES):
            try:
                element = self.find_visible(locator)
                element.clear()
                element.send_keys(text)
                return
            except StaleElementReferenceException:
                if attempt == self.RETRIES - 1:
                    raise

    def is_visible(self, locator):
        try:
            self.find_visible(locator)
            return True
        except TimeoutException:
            return False

    def wait_for_url_contains(self, fragment):
        return self.wait.until(EC.url_contains(fragment))

    def wait_for_page_loaded(self):
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    def current_path(self):
        try:
            return self.driver.execute_script("return location.pathname")
        except WebDriverException:
            return "?"
    def js_type(self, locator, text):
        # Klik przez JS ustawia fokus w polu, potem prawdziwe nacisniecia klawiszy
        from selenium.webdriver.common.action_chains import ActionChains
        self.js_click(locator)
        ActionChains(self.driver).send_keys(text).perform()


    def js_text_visible(self, xpath):
        # Czeka, az element z XPath bedzie widoczny (jedno wywolanie JS)
        script = """
        const r = document.evaluate(arguments[0], document, null, 7, null);
        for (let i = 0; i < r.snapshotLength; i++) {
            if (r.snapshotItem(i).getClientRects().length > 0) { return true; }
        }
        return false;
        """
        try:
            self.wait.until(lambda d: d.execute_script(script, xpath))
            return True
        except TimeoutException:
            return False


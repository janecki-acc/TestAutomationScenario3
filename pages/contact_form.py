from datetime import datetime

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class ContactForm(BasePage):

    FORM_HEADER = (
        By.XPATH,
        "//h2[normalize-space()='New Contact']"
    )

    SAVE_BUTTON = (
        By.XPATH,
        "//button[@name='SaveEdit']"
    )

    def __init__(self, driver):
        super().__init__(driver)

        suffix = datetime.now().strftime("%Y%m%d%H%M%S")

        self.first_name = "Automation"
        self.last_name = f"Test{suffix}"
        self.full_name = f"{self.first_name} {self.last_name}"

        self.email = f"automation.test{suffix}@example.com"

    def is_opened(self):
        return self.js_is_visible(self.FORM_HEADER)

    def _field_xpath(self, name):
        return f"//input[@name='{name}']"

    def _set_field(self, name, value):
        xpath = self._field_xpath(name)

        script = """
        const result = document.evaluate(
            arguments[0],
            document,
            null,
            XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,
            null
        );

        for (let i = 0; i < result.snapshotLength; i++) {
            const el = result.snapshotItem(i);

            if (el.getClientRects().length > 0) {
                el.focus();
                return true;
            }
        }

        return false;
        """

        self.wait.until(
            lambda d: d.execute_script(script, xpath)
        )

        from selenium.webdriver.common.action_chains import ActionChains
        from selenium.webdriver.common.keys import Keys

        ActionChains(self.driver) \
            .key_down(Keys.CONTROL) \
            .send_keys("a") \
            .key_up(Keys.CONTROL) \
            .send_keys(value) \
            .perform()

    def _select_picklist(self, label, value):
        button = (
            By.XPATH,
            f"//button[@role='combobox' and @aria-label='{label}']"
        )

        option = (
            By.XPATH,
            "//lightning-base-combobox-item[@role='option' "
            f"and normalize-space(.)='{value}']"
        )

        self.js_click(button)
        self.js_click(option)

    def fill_contact_information(self):

        # Salutation
        self._select_picklist("Salutation", "Mr.")

        # Name
        self._set_field("firstName", self.first_name)
        self._set_field("lastName", self.last_name)

        # Contact information
        fields = {
            "Phone": "123456789",
            "HomePhone": "123456780",
            "MobilePhone": "123456781",
            "OtherPhone": "123456782",
            "Title": "QA Automation Engineer",
            "Department": "Quality Assurance",
            "Fax": "123456783",
            "Email": self.email,
            "AssistantName": "Test Assistant",
            "AssistantPhone": "123456784",
        }

        for name, value in fields.items():
            self._set_field(name, value)

        # Lead Source
        self._select_picklist("Lead Source", "Web")

        # Birthdate
        self.set_birthdate()

        # Account Name: inherited from Burlington Account.
        # Reports To: optional, left empty.
        # Owner: default Salesforce user.

    def save(self):
        self.js_click(self.SAVE_BUTTON)

    def wait_until_closed(self):
        try:
            WebDriverWait(self.driver, 20).until(
                lambda d: not self._js_visible(
                    self.FORM_HEADER[1],
                    False
                )
            )
            return True
        except TimeoutException:
            return False
    def diagnose_save(self):
        script = """
        const visible = el =>
            el.getClientRects().length > 0 &&
            getComputedStyle(el).visibility !== "hidden";

        const errors = [];

        document.querySelectorAll(
            "[role='alert'], .slds-form-element__help, " +
            ".slds-has-error, .errorsList, .pageError"
        ).forEach(el => {
            if (!visible(el)) return;

            const text = (el.innerText || "").trim();

            if (text) errors.push(text.slice(0, 300));
        });

        const birthdate = document.querySelector(
            "input[name='Birthdate']"
        );

        const modal = [...document.querySelectorAll("h2")]
            .find(el => el.innerText.trim() === "New Contact");

        return {
            modalVisible: !!modal && visible(modal),
            birthdate: birthdate ? birthdate.value : null,
            birthdateValid: birthdate ? birthdate.validity.valid : null,
            errors: [...new Set(errors)].slice(0, 15),
            path: location.pathname
        };
        """

        return self.driver.execute_script(script)

    def set_birthdate(self):
        from selenium.webdriver.common.action_chains import ActionChains
        from selenium.webdriver.common.keys import Keys

        script = """
        const result = document.evaluate(
            "//input[@name='Birthdate']",
            document,
            null,
            XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,
            null
        );

        for (let i = 0; i < result.snapshotLength; i++) {
            const el = result.snapshotItem(i);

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
            .send_keys("15.01.2000") \
            .send_keys(Keys.TAB) \
            .perform()

        actual = self.driver.execute_script(
            """
            const result = document.evaluate(
                "//input[@name='Birthdate']",
                document,
                null,
                XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,
                null
            );

            for (let i = 0; i < result.snapshotLength; i++) {
                const el = result.snapshotItem(i);

                if (el.getClientRects().length > 0) {
                    return el.value;
                }
            }

            return null;
            """
        )

        assert actual == "15.01.2000", (
            f"Incorrect Birthdate value: {actual}"
        )
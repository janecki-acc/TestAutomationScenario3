from urllib.parse import urlparse

from pages.login_page import LoginPage
from pages.setup_home_page import SetupHomePage


def test_salesforce_login_ci(driver, credentials):
    login_page = LoginPage(driver)

    login_page.open()

    assert login_page.is_opened(), (
        "Salesforce login page is not visible"
    )

    login_page.login(
        credentials["username"],
        credentials["password"]
    )

    setup_page = SetupHomePage(driver)

    if setup_page.is_opened():
        print("[LOGIN] Setup Home opened successfully")
        return

    current_url = driver.current_url
    parsed_url = urlparse(current_url)

    print("[LOGIN DIAGNOSTICS]")
    print("Host:", parsed_url.hostname)
    print("Path:", parsed_url.path)

    raise AssertionError(
        "Salesforce Setup Home was not opened. "
        "Identity verification or another login step may be required."
    )

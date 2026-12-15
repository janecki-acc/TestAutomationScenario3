from pages.login_page import LoginPage
from pages.setup_home_page import SetupHomePage


def test_e2e_salesforce(driver, credentials):
    # Step 1: Open Salesforce login page
    login_page = LoginPage(driver)
    login_page.open()
    assert login_page.is_opened(), "Salesforce login page is not opened"

    # Step 2: Log in with credentials from prerequisites
    login_page.login(credentials["username"], credentials["password"])
    setup_home = SetupHomePage(driver)
    assert setup_home.is_opened(), "Salesforce Setup Home page is not opened"
import pytest
from pages.account_page import AccountPage
from pages.accounts_page import AccountsPage
from pages.app_launcher import AppLauncher
from pages.login_page import LoginPage
from pages.sales_home_page import SalesHomePage
from pages.setup_home_page import SetupHomePage


def test_e2e_salesforce(driver, credentials):
    # Step 1: Open Salesforce login page
    login_page = LoginPage(driver)
    login_page.open()
    assert login_page.is_opened(), "Salesforce login page is not opened"

    # Step 2: Log in with credentials from prerequisites
    login_page.login(credentials["username"], credentials["password"])

    if not SetupHomePage(driver).is_opened():
        print("[LOGIN DIAGNOSTICS]")
        print("Current URL:", driver.current_url)
        print("Page title:", driver.title)

        pytest.fail(
            "Salesforce Setup Home not opened. "
            "Check whether identity verification is required.",
            pytrace=False
        )

    # Step 3: Open App Launcher, search for Sales and open it
    app_launcher = AppLauncher(driver)
    assert app_launcher.open(), "App Launcher search field is not visible"
    app_launcher.open_app("Sales")
    sales_home = SalesHomePage(driver)
    assert sales_home.is_opened(), (
        f"Sales Home is not opened | aplikacja: {sales_home.get_app_name()} "
        f"| strona: {sales_home.current_path()} | {sales_home.debug_header()}"
    )

    # Step 4: Open Accounts tab
    accounts_page = AccountsPage(driver)
    accounts_page.open()
    assert accounts_page.is_opened(), (
        f"Accounts page is not opened | strona: {accounts_page.current_path()}"
    )

    # Step 5: Select All Accounts list view
    accounts_page.select_list_view("All Accounts")
    assert accounts_page.is_list_view_selected("All Accounts"), (
        f"All Accounts list view is not selected | strona: {accounts_page.current_path()}"
    )

    # Step 6: Open account and click Edit
    accounts_page.open_first_account()
    account_page = AccountPage(driver)
    assert account_page.is_opened(), (
        f"Account record page is not opened | strona: {account_page.current_path()}"
    )
    account_page.click_edit()
    assert account_page.is_edit_form_opened(), (
        f"Edit form is not opened | strona: {account_page.current_path()}"
    )

    # Step 7: Edit Account fields and save
    account_page.select_parent_account()
    account_page.set_phone()
    account_page.set_rating()
    account_page.save()

    assert account_page.is_saved(), (
        "Account save confirmation was not displayed"
    )

    # Step 8: Verify saved Account details
    account_page.open_details()

    parent_account = account_page.get_detail_value("Parent Account")
    phone = account_page.get_detail_value("Phone")
    rating = account_page.get_detail_value("Rating")

    assert "Dickenson plc" in parent_account, (
        f"Incorrect Parent Account: {parent_account}"
    )

    assert phone == "123456789", (
        f"Incorrect Phone: {phone}"
    )

    assert rating == "Hot", (
        f"Incorrect Rating: {rating}"
    )

    # Step 9: Open Related tab
    account_page.open_related()

    assert account_page.is_related_opened(), (
        "Related tab is not active"
    )

    assert account_page.is_contacts_section_visible(), (
        "Contacts section is not visible"
    )

    # Step 10: Open New Contact form
    account_page.click_new_contact()

    from pages.contact_form import ContactForm

    contact_form = ContactForm(driver)

    assert contact_form.is_opened(), (
        "New Contact form is not opened"
    )

    # Step 11: Create Contact
    contact_form.fill_contact_information()

    created_contact_name = contact_form.full_name

    contact_form.save()

    if not contact_form.wait_until_closed():
        diagnosis = contact_form.diagnose_save()
        pytest.fail(
            f"New Contact save failed | diagnosis: {diagnosis}",
            pytrace=False
        )

    # Verify the new contact appears in Contacts related list
    contact_xpath = (
        "//*[contains(normalize-space(.),"
        f"'{created_contact_name}')]"
    )

    assert account_page.js_text_visible(contact_xpath), (
        f"Created contact not found: {created_contact_name}"
    )

    # Step 12: Open newly created Contact
    account_page.open_contact(created_contact_name)

    from pages.contact_page import ContactPage

    contact_page = ContactPage(driver)

    assert contact_page.is_opened(created_contact_name), (
        f"Contact record is not opened: {created_contact_name}"
    )

    # Step 13: Verify Contact Details
    contact_page.open_details()

    expected_values = {
        "Phone": "123456789",
        "Home Phone": "123456780",
        "Mobile": "123456781",
        "Title": "QA Automation Engineer",
        "Other Phone": "123456782",
        "Department": "Quality Assurance",
        "Fax": "123456783",
        "Birthdate": "15.01.2000",
        "Email": contact_form.email,
        "Assistant": "Test Assistant",
        "Lead Source": "Web",
        "Asst. Phone": "123456784",
    }

    for field, expected in expected_values.items():
        actual = contact_page.get_detail_value(field)

        assert actual == expected, (
            f"Incorrect {field}: expected {expected}, got {actual}"
        )

    name = contact_page.get_detail_value("Name")

    assert created_contact_name in name, (
        f"Incorrect Contact Name: {name}"
    )

    account = contact_page.get_detail_value("Account Name")

    assert "Burlington Textiles Corp of America" in account, (
        f"Incorrect Account Name: {account}"
    )

    # Step 14: Verify Contact in Global Search
    result_url = contact_page.search_contact_globally(
        created_contact_name
    )

    assert "/lightning/r/" in result_url, (
        f"Contact search result has incorrect URL: {result_url}"
    )

    # Step 15: Log Out
    assert contact_page.logout(), (
        "Salesforce logout failed"
    )

    print("[STEP 15] Logout successful")

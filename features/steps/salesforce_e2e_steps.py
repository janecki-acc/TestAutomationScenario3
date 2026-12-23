from behave import when, then

from pages.account_page import AccountPage
from pages.contact_form import ContactForm
from pages.contact_page import ContactPage


@when("I open the first Account for editing")
def open_account_edit(context):
    context.accounts_page.open_first_account()
    context.account_page = AccountPage(context.driver)
    assert context.account_page.is_opened(), "Account page not opened"
    context.account_page.click_edit()


@then("the Account edit form should be visible")
def verify_account_edit(context):
    assert context.account_page.is_edit_form_opened(), "Edit form not visible"


@when("I update and save the Account")
def update_account(context):
    page = context.account_page
    page.select_parent_account()
    page.set_phone()
    page.set_rating()
    page.save()


@then("the Account changes should be saved")
def verify_account_saved(context):
    assert context.account_page.is_saved(), "Account save failed"


@then("the Account details should match expected values")
def verify_account_details(context):
    page = context.account_page
    page.open_details()

    expected = {
        "Parent Account": "Dickenson plc",
        "Phone": "123456789",
        "Rating": "Hot",
    }

    for field, value in expected.items():
        actual = page.get_detail_value(field)
        if field == "Parent Account":
            assert value in actual, f"{field}: {actual}"
        else:
            assert actual == value, f"{field}: expected {value}, got {actual}"


@when("I open the Account Related tab")
def open_related(context):
    context.account_page.open_related()


@then("the Contacts section should be visible")
def verify_related(context):
    assert context.account_page.is_related_opened(), "Related tab not active"
    assert context.account_page.is_contacts_section_visible(), "Contacts not visible"


@when("I open the New Contact form")
def open_contact_form(context):
    context.account_page.click_new_contact()
    context.contact_form = ContactForm(context.driver)


@then("the New Contact form should be visible")
def verify_contact_form(context):
    assert context.contact_form.is_opened(), "New Contact form not visible"


@when("I create a Contact")
def create_contact(context):
    form = context.contact_form
    form.fill_contact_information()
    context.created_contact_name = form.full_name
    form.save()

    assert form.wait_until_closed(), (
        f"Contact save failed: {form.diagnose_save()}"
    )


@then("the Contact should appear in the related list")
def verify_contact_created(context):
    name = context.created_contact_name
    xpath = f"//*[contains(normalize-space(.), '{name}')]"

    assert context.account_page.js_text_visible(xpath), (
        f"Created Contact not found: {name}"
    )


@when("I open the created Contact")
def open_created_contact(context):
    context.account_page.open_contact(context.created_contact_name)
    context.contact_page = ContactPage(context.driver)


@then("the created Contact page should be visible")
def verify_created_contact(context):
    assert context.contact_page.is_opened(context.created_contact_name), (
        "Created Contact page not opened"
    )


@then("the Contact details should match expected values")
def verify_contact_details(context):
    page = context.contact_page
    page.open_details()

    expected = {
        "Phone": "123456789",
        "Home Phone": "123456780",
        "Mobile": "123456781",
        "Title": "QA Automation Engineer",
        "Other Phone": "123456782",
        "Department": "Quality Assurance",
        "Fax": "123456783",
        "Birthdate": "15.01.2000",
        "Email": context.contact_form.email,
        "Assistant": "Test Assistant",
        "Lead Source": "Web",
        "Asst. Phone": "123456784",
    }

    for field, value in expected.items():
        actual = page.get_detail_value(field)
        assert actual == value, (
            f"{field}: expected {value}, got {actual}"
        )

    name = page.get_detail_value("Name")
    assert context.created_contact_name in name, (
        f"Incorrect Contact Name: {name}"
    )

    account = page.get_detail_value("Account Name")
    assert "Burlington Textiles Corp of America" in account, (
        f"Incorrect Account Name: {account}"
    )


@when("I search for the Contact globally")
def search_contact(context):
    context.search_result_url = (
        context.contact_page.search_contact_globally(
            context.created_contact_name
        )
    )


@then("the Contact should be found in Global Search")
def verify_global_search(context):
    assert "/lightning/r/" in context.search_result_url, (
        f"Incorrect search result URL: {context.search_result_url}"
    )


@when("I log out of Salesforce")
def logout(context):
    context.logout_successful = context.contact_page.logout()


@then("Salesforce logout should succeed")
def verify_logout(context):
    assert context.logout_successful, "Salesforce logout failed"

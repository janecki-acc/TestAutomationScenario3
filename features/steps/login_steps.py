from behave import given, then
from pages.login_page import LoginPage

@given("the Salesforce login page is opened")
def step_open_login(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.open()

@then("the Salesforce login form should be visible")
def step_verify_login(context):
    assert context.login_page.is_opened(), "Salesforce login page is not opened"

from behave import when
import os
from dotenv import load_dotenv
from pages.setup_home_page import SetupHomePage

load_dotenv()

@when("I log in with Salesforce credentials")
def step_login(context):
    username = os.getenv("SF_USERNAME")
    password = os.getenv("SF_PASSWORD")
    assert username and password and username != "wpisz_username", "Missing Salesforce credentials in .env"
    context.login_page.login(username, password)

@then("the Salesforce Setup Home page should be visible")
def step_verify_setup(context):
    assert SetupHomePage(context.driver).is_opened(), "Salesforce Setup Home page is not opened"

from pages.app_launcher import AppLauncher
from pages.sales_home_page import SalesHomePage

@when("I open the Sales application")
def step_open_sales(context):
    launcher = AppLauncher(context.driver)
    assert launcher.open(), "App Launcher search field is not visible"
    launcher.open_app("Sales")

@then("the Salesforce Sales Home page should be visible")
def step_verify_sales(context):
    sales_home = SalesHomePage(context.driver)
    assert sales_home.is_opened(), (
        f"Sales Home is not opened: {sales_home.current_path()}"
    )

from pages.accounts_page import AccountsPage

@when("I open the Accounts page")
def step_open_accounts(context):
    context.accounts_page = AccountsPage(context.driver)
    context.accounts_page.open()

@then("the Accounts page should be visible")
def step_verify_accounts(context):
    assert context.accounts_page.is_opened(), "Accounts page is not opened"

@when("I select the All Accounts list view")
def step_select_all_accounts(context):
    context.accounts_page.select_list_view("All Accounts")

@then("the All Accounts list view should be selected")
def step_verify_all_accounts(context):
    assert context.accounts_page.is_list_view_selected("All Accounts"), (
        "All Accounts list view is not selected"
    )

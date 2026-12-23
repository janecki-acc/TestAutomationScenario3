Feature: Salesforce login

  Scenario: Open Salesforce login page
    Given the Salesforce login page is opened
    Then the Salesforce login form should be visible

  Scenario: Successful Salesforce login
    Given the Salesforce login page is opened
    When I log in with Salesforce credentials
    Then the Salesforce Setup Home page should be visible

  Scenario: Open Salesforce Sales application
    Given the Salesforce login page is opened
    When I log in with Salesforce credentials
    And I open the Sales application
    Then the Salesforce Sales Home page should be visible

  Scenario: Open Salesforce Accounts
    Given the Salesforce login page is opened
    When I log in with Salesforce credentials
    And I open the Sales application
    And I open the Accounts page
    Then the Accounts page should be visible
    When I select the All Accounts list view
    Then the All Accounts list view should be selected

Feature: Salesforce end-to-end workflow

  @e2e
  Scenario: Complete Salesforce workflow
    Given the Salesforce login page is opened
    When I log in with Salesforce credentials
    Then the Salesforce Setup Home page should be visible
    When I open the Sales application
    Then the Salesforce Sales Home page should be visible
    When I open the Accounts page
    Then the Accounts page should be visible
    When I select the All Accounts list view
    Then the All Accounts list view should be selected
    When I open the first Account for editing
    Then the Account edit form should be visible
    When I update and save the Account
    Then the Account changes should be saved
    Then the Account details should match expected values
    When I open the Account Related tab
    Then the Contacts section should be visible
    When I open the New Contact form
    Then the New Contact form should be visible
    When I create a Contact
    Then the Contact should appear in the related list
    When I open the created Contact
    Then the created Contact page should be visible
    Then the Contact details should match expected values
    When I search for the Contact globally
    Then the Contact should be found in Global Search
    When I log out of Salesforce
    Then Salesforce logout should succeed

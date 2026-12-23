from selenium import webdriver


def test_selenium_headless(driver):
    driver.get("https://example.com")

    assert driver.title == "Example Domain", (
        f"Unexpected page title: {driver.title}"
    )

    print(
        f"[BROWSER] {driver.capabilities['browserName']} "
        f"[RESULT] PASSED"
    )

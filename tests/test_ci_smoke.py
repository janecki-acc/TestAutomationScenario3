from selenium import webdriver


def test_selenium_headless():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://example.com")
        assert driver.title == "Example Domain"
    finally:
        driver.quit()

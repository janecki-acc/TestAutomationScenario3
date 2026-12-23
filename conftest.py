import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
PROFILES_DIR = BASE_DIR / "browser_profiles"

SUPPORTED_BROWSERS = ("chrome", "edge", "firefox")


def create_driver():
    browser = os.getenv("BROWSER", "chrome").strip().lower()
    headless = os.getenv("HEADLESS", "false").strip().lower() == "true"

    if browser not in SUPPORTED_BROWSERS:
        raise ValueError(
            f"Unsupported browser: {browser}. "
            f"Supported browsers: {', '.join(SUPPORTED_BROWSERS)}"
        )

    PROFILES_DIR.mkdir(parents=True, exist_ok=True)

    if browser == "chrome":
        options = webdriver.ChromeOptions()

        profile_dir = PROFILES_DIR / "chrome"
        profile_dir.mkdir(parents=True, exist_ok=True)

        options.add_argument(
            f"--user-data-dir={profile_dir.resolve()}"
        )
        options.add_argument("--disable-notifications")

        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        else:
            options.add_argument("--start-maximized")

        return webdriver.Chrome(options=options)

    if browser == "edge":
        options = webdriver.EdgeOptions()

        profile_dir = PROFILES_DIR / "edge"
        profile_dir.mkdir(parents=True, exist_ok=True)

        options.add_argument(
            f"--user-data-dir={profile_dir.resolve()}"
        )
        options.add_argument("--disable-notifications")

        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        else:
            options.add_argument("--start-maximized")

        return webdriver.Edge(options=options)

    if browser == "firefox":
        options = webdriver.FirefoxOptions()

        if headless:
            options.add_argument("-headless")

        return webdriver.Firefox(options=options)


@pytest.fixture
def driver():
    browser_driver = create_driver()

    try:
        yield browser_driver
    finally:
        browser_driver.quit()


@pytest.fixture
def credentials():
    username = os.getenv("SF_USERNAME")
    password = os.getenv("SF_PASSWORD")

    if not username or not password or username == "wpisz_username":
        pytest.fail(
            "Uzupelnij SF_USERNAME i SF_PASSWORD w pliku .env",
            pytrace=False
        )

    return {
        "username": username,
        "password": password
    }

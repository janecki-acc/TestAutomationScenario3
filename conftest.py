import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver

load_dotenv()

PROFILE_DIR = Path(__file__).parent / "chrome_profile"


def create_driver():
    options = webdriver.ChromeOptions()

    options.add_argument(f"--user-data-dir={PROFILE_DIR}")
    options.add_argument("--disable-notifications")

    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
    else:
        options.add_argument("--start-maximized")

    return webdriver.Chrome(options=options)


@pytest.fixture
def driver():
    driver = create_driver()
    yield driver
    driver.quit()


@pytest.fixture
def credentials():
    username = os.getenv("SF_USERNAME")
    password = os.getenv("SF_PASSWORD")
    if not username or not password or username == "wpisz_username":
        pytest.fail("Uzupelnij SF_USERNAME i SF_PASSWORD w pliku .env")
    return {"username": username, "password": password}
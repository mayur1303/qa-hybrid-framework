from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from api.booking_client import BookingClient
from config import config
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.helpers import load_json

SCREENSHOT_DIR = Path("reports/screenshots")


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run Chrome in headless mode")


@pytest.fixture
def driver(request):
    options = Options()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    drv = webdriver.Chrome(options=options)
    request.node.driver = drv
    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = getattr(item, "driver", None)
        if drv:
            SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            drv.save_screenshot(str(SCREENSHOT_DIR / f"{item.name}_{stamp}.png"))


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


@pytest.fixture
def inventory_page(driver, login_page):
    user = load_json("users.json")["valid_user"]
    login_page.login(user["username"], user["password"])
    return InventoryPage(driver)


@pytest.fixture(scope="session")
def booking_client():
    return BookingClient()


@pytest.fixture(scope="session")
def auth_token(booking_client):
    resp = booking_client.get_token(config.API_USER, config.API_PASSWORD)
    assert resp.status_code == 200
    return resp.json()["token"]


@pytest.fixture
def booking_payload():
    return {
        "firstname": "Mayur",
        "lastname": "QA",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2025-01-01", "checkout": "2025-01-05"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def created_booking(booking_client, booking_payload, auth_token):
    """Creates a booking through the API and cleans it up afterwards."""
    resp = booking_client.create_booking(booking_payload)
    assert resp.status_code == 200
    booking_id = resp.json()["bookingid"]
    yield booking_id
    booking_client.delete_booking(booking_id, auth_token)

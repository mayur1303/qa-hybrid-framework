import pytest

from utils.helpers import load_json

USERS = load_json("users.json")


@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login(login_page, driver):
    login_page.login(**USERS["valid_user"])
    assert "inventory" in driver.current_url


@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.parametrize("creds", USERS["invalid_logins"],
                         ids=lambda c: f"{c['username'] or 'blank'}-{c['password'] or 'blank'}")
def test_invalid_login(login_page, creds):
    login_page.login(creds["username"], creds["password"])
    assert creds["error"] in login_page.error_message()


@pytest.mark.ui
@pytest.mark.negative
def test_locked_out_user(login_page):
    login_page.login(**USERS["locked_user"])
    assert "locked out" in login_page.error_message()


@pytest.mark.ui
@pytest.mark.regression
def test_logout(inventory_page, login_page):
    inventory_page.logout()
    assert login_page.is_visible(login_page.LOGIN_BTN)

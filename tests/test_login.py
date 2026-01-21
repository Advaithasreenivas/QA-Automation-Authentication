import pytest
from pages.login_page import LoginPage
from data.login_data import login_test_data
from utils.logger import get_logger

logger = get_logger()

@pytest.mark.parametrize("username,password,expected", login_test_data)
def test_login(driver, username, password, expected):
    login = LoginPage(driver)
    login.open("https://the-internet.herokuapp.com/login")

    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    if expected == "success":
        assert "secure" in driver.current_url
        logger.info("Login successful")
    else:
        error = login.get_error_message()
        assert "invalid" in error.lower()
        logger.info("Invalid login validated")

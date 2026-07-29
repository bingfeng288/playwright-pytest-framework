"""
Login functionality tests - data-driven with Allure reporting.
Tests valid login, invalid credentials, locked accounts, and empty fields.
"""
import pytest
import allure
from pages.login_page import LoginPage
from pages.home_page import HomePage
from utils.data_loader import get_login_data, parametrize_ids


@allure.epic("SauceDemo")
@allure.feature("Authentication")
class TestLogin:
    """Test suite for login functionality."""

    @pytest.mark.smoke
    @pytest.mark.ui
    @allure.story("Valid Login")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_successful_login(self, page):
        """Verify standard user can log in and see the product page."""
        login_page = LoginPage(page)
        home_page = HomePage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        assert home_page.is_loaded(), "Home page should be loaded after login"
        assert home_page.get_page_title() == "Products"

    @pytest.mark.ui
    @allure.story("Valid Login")
    @pytest.mark.parametrize(
        "data",
        get_login_data("valid_login"),
        ids=parametrize_ids(get_login_data("valid_login"))
    )
    def test_valid_users_can_login(self, page, data):
        """Data-driven: all valid users should be able to log in."""
        login_page = LoginPage(page)
        home_page = HomePage(page)

        login_page.open()
        login_page.login(data["username"], data["password"])

        assert home_page.is_loaded()

    @pytest.mark.ui
    @allure.story("Invalid Login")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize(
        "data",
        get_login_data("invalid_login"),
        ids=parametrize_ids(get_login_data("invalid_login"))
    )
    def test_invalid_login_shows_error(self, page, data):
        """Data-driven: invalid credentials should show appropriate error."""
        login_page = LoginPage(page)

        login_page.open()
        login_page.login(data["username"], data["password"])

        assert login_page.is_error_displayed(), "Error message should be visible"
        error_text = login_page.get_error_message()
        assert data["expected_error"] in error_text

    @pytest.mark.ui
    @allure.story("Session")
    @allure.severity(allure.severity_level.NORMAL)
    def test_logout_returns_to_login(self, page):
        """Verify logout navigates back to the login page."""
        login_page = LoginPage(page)
        home_page = HomePage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        assert home_page.is_loaded()

        home_page.logout()

        assert login_page.is_visible(LoginPage.INPUT_USERNAME)
        assert "saucedemo.com" in page.url

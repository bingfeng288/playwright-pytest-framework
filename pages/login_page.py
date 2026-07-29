"""
Login Page Object for SauceDemo application.
Encapsulates all login-related interactions and validations.
"""
import allure
from pages.base_page import BasePage
from utils.logger import logger


class LoginPage(BasePage):
    """Page Object for the SauceDemo login page."""

    # Locators
    INPUT_USERNAME = "#user-name"
    INPUT_PASSWORD = "#password"
    BTN_LOGIN = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    def open(self):
        """Navigate to the login page."""
        self.navigate("/")
        self.wait_for_selector(self.INPUT_USERNAME)
        return self

    @allure.step("Enter username: {username}")
    def enter_username(self, username: str):
        """Enter username into the login form."""
        self.fill(self.INPUT_USERNAME, username, "username field")
        return self

    @allure.step("Enter password")
    def enter_password(self, password: str):
        """Enter password into the login form."""
        self.fill(self.INPUT_PASSWORD, password, "password field")
        return self

    @allure.step("Click login button")
    def click_login(self):
        """Click the login button."""
        self.click(self.BTN_LOGIN, "login button")
        return self

    @allure.step("Login with credentials: {username}")
    def login(self, username: str, password: str):
        """Perform complete login flow."""
        logger.info(f"Logging in as: {username}")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def get_error_message(self) -> str:
        """Get the error message text displayed on failed login."""
        self.wait_for_selector(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        """Check if an error message is displayed."""
        return self.is_visible(self.ERROR_MESSAGE)

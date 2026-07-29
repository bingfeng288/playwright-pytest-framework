"""
Base Page Object - foundation for all page objects.
Encapsulates common Playwright operations with logging, waits, and error handling.
"""
from playwright.sync_api import Page, expect, Locator
from config.settings import settings
from utils.logger import logger


class BasePage:
    """Base class providing common page interactions and assertions."""

    def __init__(self, page: Page):
        self.page = page
        self.timeout = settings.timeout

    def navigate(self, path: str = "/"):
        """Navigate to a path relative to base_url."""
        url = f"{settings.app.base_url}{path}"
        logger.info(f"Navigating to: {url}")
        self.page.goto(url, timeout=self.timeout.navigation)
        return self

    def get_title(self) -> str:
        """Get current page title."""
        return self.page.title()

    def get_url(self) -> str:
        """Get current page URL."""
        return self.page.url

    # --- Element Interactions ---

    def click(self, selector: str, description: str = ""):
        """Click an element with logging."""
        desc = description or selector
        logger.debug(f"Clicking: {desc}")
        self.page.click(selector, timeout=self.timeout.action)
        return self

    def fill(self, selector: str, value: str, description: str = ""):
        """Fill an input field with logging."""
        desc = description or selector
        logger.debug(f"Filling '{desc}' with: {value}")
        self.page.fill(selector, value, timeout=self.timeout.action)
        return self

    def get_text(self, selector: str) -> str:
        """Get text content of an element."""
        return self.page.text_content(selector, timeout=self.timeout.action)

    def is_visible(self, selector: str) -> bool:
        """Check if an element is visible."""
        return self.page.is_visible(selector, timeout=self.timeout.expect)

    def get_locator(self, selector: str) -> Locator:
        """Get a Playwright Locator for advanced interactions."""
        return self.page.locator(selector)

    def count_elements(self, selector: str) -> int:
        """Count elements matching a selector."""
        return self.page.locator(selector).count()

    # --- Waits ---

    def wait_for_selector(self, selector: str, state: str = "visible"):
        """Wait for an element to reach a specific state."""
        self.page.wait_for_selector(selector, state=state, timeout=self.timeout.action)
        return self

    def wait_for_load_state(self, state: str = "networkidle"):
        """Wait for page load state."""
        self.page.wait_for_load_state(state, timeout=self.timeout.navigation)
        return self

    # --- Assertions ---

    def expect_visible(self, selector: str):
        """Assert element is visible."""
        expect(self.page.locator(selector)).to_be_visible(timeout=self.timeout.expect)
        return self

    def expect_text(self, selector: str, text: str):
        """Assert element contains expected text."""
        expect(self.page.locator(selector)).to_contain_text(text, timeout=self.timeout.expect)
        return self

    def expect_url_contains(self, text: str):
        """Assert current URL contains text."""
        expect(self.page).to_have_url(f"*{text}*", timeout=self.timeout.expect)
        return self

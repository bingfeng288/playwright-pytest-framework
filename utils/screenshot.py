"""
Screenshot and artifact capture utilities.
Automatically captures screenshots on test failure for debugging.
"""
import os
from datetime import datetime
from playwright.sync_api import Page
from utils.logger import logger

SCREENSHOT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "reports", "screenshots"
)


def capture_screenshot(page: Page, name: str = "") -> str:
    """Capture a screenshot and return the file path."""
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = name.replace(" ", "_").replace("/", "_")[:50]
    filename = f"{safe_name}_{timestamp}.png"
    filepath = os.path.join(SCREENSHOT_DIR, filename)

    page.screenshot(path=filepath, full_page=True)
    logger.info(f"Screenshot saved: {filepath}")
    return filepath


def attach_screenshot_to_allure(page: Page, name: str = "failure"):
    """Capture screenshot and attach to Allure report."""
    try:
        import allure
        screenshot_bytes = page.screenshot(full_page=True)
        allure.attach(
            screenshot_bytes,
            name=f"screenshot_{name}",
            attachment_type=allure.attachment_type.PNG
        )
    except ImportError:
        capture_screenshot(page, name)

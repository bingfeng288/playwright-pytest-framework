"""
Root conftest.py - shared fixtures for all test types.
Provides browser setup, page management, and automatic screenshot on failure.
"""
import pytest
import allure
from playwright.sync_api import sync_playwright, Page, Browser
from config.settings import settings
from utils.logger import logger
from utils.screenshot import attach_screenshot_to_allure


@pytest.fixture(scope="session")
def browser_instance():
    """Session-scoped browser instance (shared across all tests)."""
    with sync_playwright() as p:
        browser_type = getattr(p, settings.browser.browser)
        browser = browser_type.launch(
            headless=settings.browser.headless,
            slow_mo=settings.browser.slow_mo,
        )
        logger.info(
            f"Browser launched: {settings.browser.browser} "
            f"(headless={settings.browser.headless})"
        )
        yield browser
        browser.close()
        logger.info("Browser closed.")


@pytest.fixture(scope="function")
def page(browser_instance: Browser) -> Page:
    """Function-scoped page with fresh context for test isolation."""
    context = browser_instance.new_context(
        viewport={
            "width": settings.browser.viewport_width,
            "height": settings.browser.viewport_height,
        }
    )
    pg = context.new_page()
    pg.set_default_timeout(settings.timeout.action)

    yield pg

    pg.close()
    context.close()


@pytest.fixture(autouse=True)
def test_lifecycle(request, page: Page):
    """Automatic screenshot capture on test failure."""
    yield
    if request.node.rep_call and request.node.rep_call.failed:
        if settings.screenshot_on_failure:
            logger.warning(f"Test FAILED: {request.node.name} - capturing screenshot")
            attach_screenshot_to_allure(page, request.node.name)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store test result on the item for use in fixtures."""
    import pluggy
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

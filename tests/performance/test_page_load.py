"""
Performance tests using Playwright's built-in metrics.
Measures page load time, resource count, and basic web vitals.
Demonstrates performance testing capability without external tools.
"""
import pytest
import allure
from pages.login_page import LoginPage
from pages.home_page import HomePage
from config.settings import settings
from utils.logger import logger


@allure.epic("Performance")
@allure.feature("Page Load")
class TestPagePerformance:
    """Test suite for page load performance metrics."""

    @pytest.mark.perf
    @allure.story("Login Page Load")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_page_load_time(self, page):
        """Verify login page loads within 3 seconds."""
        start = page.evaluate("() => performance.now()")
        page.goto(settings.app.base_url, wait_until="networkidle")
        load_time = page.evaluate("() => performance.timing.loadEventEnd - performance.timing.navigationStart")

        logger.info(f"Login page load time: {load_time}ms")
        allure.attach(str(load_time), name="load_time_ms", attachment_type=allure.attachment_type.TEXT)

        assert load_time < 3000, f"Page load too slow: {load_time}ms (threshold: 3000ms)"

    @pytest.mark.perf
    @allure.story("Home Page Load")
    @allure.severity(allure.severity_level.NORMAL)
    def test_home_page_load_after_login(self, page):
        """Verify home page loads quickly after authentication."""
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        # Measure DOM content loaded time
        dom_ready = page.evaluate(
            "() => performance.timing.domContentLoadedEventEnd - performance.timing.navigationStart"
        )
        logger.info(f"Home page DOM ready: {dom_ready}ms")

        assert dom_ready < 5000, f"DOM ready too slow: {dom_ready}ms"

    @pytest.mark.perf
    @allure.story("Resource Count")
    @allure.severity(allure.severity_level.MINOR)
    def test_page_resource_count_reasonable(self, page):
        """Verify the page doesn't load an excessive number of resources."""
        resources = []
        page.on("response", lambda resp: resources.append(resp.url))

        page.goto(settings.app.base_url, wait_until="networkidle")

        logger.info(f"Total resources loaded: {len(resources)}")
        allure.attach(
            "\n".join(resources[:20]),
            name="loaded_resources (first 20)",
            attachment_type=allure.attachment_type.TEXT
        )
        assert len(resources) < 100, f"Too many resources: {len(resources)}"

    @pytest.mark.perf
    @allure.story("Navigation Timing")
    @allure.severity(allure.severity_level.MINOR)
    def test_navigation_timing_metrics(self, page):
        """Collect and validate key navigation timing metrics."""
        page.goto(settings.app.base_url, wait_until="networkidle")

        metrics = page.evaluate("""() => {
            const t = performance.timing;
            return {
                dns: t.domainLookupEnd - t.domainLookupStart,
                tcp: t.connectEnd - t.connectStart,
                ttfb: t.responseStart - t.requestStart,
                download: t.responseEnd - t.responseStart,
                dom_parse: t.domInteractive - t.responseEnd,
                dom_ready: t.domContentLoadedEventEnd - t.navigationStart,
                full_load: t.loadEventEnd - t.navigationStart
            }
        }""")

        logger.info(f"Navigation metrics: {metrics}")
        allure.attach(
            str(metrics),
            name="navigation_timing",
            attachment_type=allure.attachment_type.TEXT
        )

        # TTFB should be under 1.5s
        assert metrics["ttfb"] < 1500, f"TTFB too high: {metrics['ttfb']}ms"
        # Full load under 5s
        assert metrics["full_load"] < 5000, f"Full load too slow: {metrics['full_load']}ms"

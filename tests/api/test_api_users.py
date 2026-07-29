"""
API interface tests using requests library.
Tests CRUD operations against JSONPlaceholder API with data-driven approach.
Demonstrates API testing capability alongside UI automation.
"""
import pytest
import allure
import requests
from config.settings import settings
from utils.data_loader import get_api_data
from utils.logger import logger


BASE_URL = settings.app.api_base_url


@pytest.fixture(scope="module")
def api_session():
    """Module-scoped requests session with common headers."""
    session = requests.Session()
    session.headers.update({
        "Content-Type": "application/json",
        "Accept": "application/json",
    })
    yield session
    session.close()


@allure.epic("API Testing")
@allure.feature("User Management")
class TestUserAPI:
    """Test suite for User CRUD API operations."""

    @pytest.mark.smoke
    @pytest.mark.api
    @allure.story("GET /users/:id")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_single_user(self, api_session):
        """Verify GET single user returns expected fields."""
        data = get_api_data()["users"]["get_single"]
        resp = api_session.get(f"{BASE_URL}{data['endpoint']}")

        assert resp.status_code == data["expected_status"]
        body = resp.json()
        for field in data["expected_fields"]:
            assert field in body, f"Missing field: {field}"
        logger.info(f"GET user 1: {body['name']} ({body['email']})")

    @pytest.mark.api
    @allure.story("GET /users")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_user_list(self, api_session):
        """Verify user list returns expected count."""
        data = get_api_data()["users"]["get_list"]
        resp = api_session.get(f"{BASE_URL}{data['endpoint']}")

        assert resp.status_code == data["expected_status"]
        body = resp.json()
        assert len(body) == data["expected_count"], f"Expected {data['expected_count']} users, got {len(body)}"

    @pytest.mark.api
    @allure.story("POST /users")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_user(self, api_session):
        """Verify POST creates a new user and returns ID."""
        data = get_api_data()["users"]["create"]
        resp = api_session.post(
            f"{BASE_URL}{data['endpoint']}",
            json=data["payload"]
        )

        assert resp.status_code == data["expected_status"]
        body = resp.json()
        assert "id" in body, "Response should contain new user ID"
        logger.info(f"Created user with ID: {body['id']}")

    @pytest.mark.api
    @allure.story("PUT /users/:id")
    @allure.severity(allure.severity_level.NORMAL)
    def test_update_user(self, api_session):
        """Verify PUT updates user data."""
        data = get_api_data()["users"]["update"]
        resp = api_session.put(
            f"{BASE_URL}{data['endpoint']}",
            json=data["payload"]
        )

        assert resp.status_code == data["expected_status"]
        body = resp.json()
        assert body["name"] == data["payload"]["name"]

    @pytest.mark.api
    @allure.story("DELETE /users/:id")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_user(self, api_session):
        """Verify DELETE returns success."""
        data = get_api_data()["users"]["delete"]
        resp = api_session.delete(f"{BASE_URL}{data['endpoint']}")

        assert resp.status_code == data["expected_status"]

    @pytest.mark.api
    @allure.story("Error Handling")
    @allure.severity(allure.severity_level.MINOR)
    def test_get_nonexistent_user_returns_404(self, api_session):
        """Verify requesting a non-existent user returns 404."""
        data = get_api_data()["users"]["not_found"]
        resp = api_session.get(f"{BASE_URL}{data['endpoint']}")

        assert resp.status_code == data["expected_status"]

    @pytest.mark.api
    @allure.story("Response Time")
    @allure.severity(allure.severity_level.MINOR)
    def test_api_response_time_under_threshold(self, api_session):
        """Verify API response time is within acceptable threshold (< 2s)."""
        resp = api_session.get(f"{BASE_URL}/users/1")
        elapsed_ms = resp.elapsed.total_seconds() * 1000

        assert elapsed_ms < 2000, f"Response too slow: {elapsed_ms:.0f}ms"
        logger.info(f"API response time: {elapsed_ms:.0f}ms")

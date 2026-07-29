"""
Product listing and interaction tests.
Tests product display, sorting, add-to-cart, and cart badge.
"""
import pytest
import allure
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.cart_page import CartPage


@pytest.fixture
def logged_in_home(page):
    """Fixture: login and return HomePage instance."""
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    home = HomePage(page)
    assert home.is_loaded()
    return home


@allure.epic("SauceDemo")
@allure.feature("Products")
class TestProducts:
    """Test suite for product listing and interactions."""

    @pytest.mark.smoke
    @pytest.mark.ui
    @allure.story("Product Display")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_products_displayed_after_login(self, logged_in_home):
        """Verify products are displayed on the home page."""
        home = logged_in_home
        count = home.get_product_count()
        assert count == 6, f"Expected 6 products, got {count}"

    @pytest.mark.ui
    @allure.story("Product Display")
    def test_product_names_not_empty(self, logged_in_home):
        """Verify all products have non-empty names."""
        names = logged_in_home.get_product_names()
        assert all(name.strip() for name in names), "All products should have names"

    @pytest.mark.ui
    @allure.story("Product Display")
    def test_product_prices_valid_format(self, logged_in_home):
        """Verify all prices follow $XX.XX format."""
        prices = logged_in_home.get_product_prices()
        for price in prices:
            assert price.startswith("$"), f"Price should start with $: {price}"
            amount = float(price.replace("$", ""))
            assert amount > 0, f"Price should be positive: {price}"

    @pytest.mark.ui
    @allure.story("Sorting")
    @allure.severity(allure.severity_level.NORMAL)
    def test_sort_by_name_asc(self, logged_in_home):
        """Verify sorting products by name (A to Z)."""
        home = logged_in_home
        home.sort_products("az")
        names = home.get_product_names()
        assert names == sorted(names), "Products should be sorted A-Z"

    @pytest.mark.ui
    @allure.story("Sorting")
    def test_sort_by_name_desc(self, logged_in_home):
        """Verify sorting products by name (Z to A)."""
        home = logged_in_home
        home.sort_products("za")
        names = home.get_product_names()
        assert names == sorted(names, reverse=True), "Products should be sorted Z-A"

    @pytest.mark.ui
    @allure.story("Sorting")
    def test_sort_by_price_low_to_high(self, logged_in_home):
        """Verify sorting products by price ascending."""
        home = logged_in_home
        home.sort_products("lohi")
        prices = [float(p.replace("$", "")) for p in home.get_product_prices()]
        assert prices == sorted(prices), "Prices should be ascending"

    @pytest.mark.smoke
    @pytest.mark.ui
    @allure.story("Cart")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_to_cart_updates_badge(self, logged_in_home):
        """Verify adding a product updates the cart badge count."""
        home = logged_in_home
        product_name = home.get_product_names()[0]

        home.add_product_to_cart(product_name)

        badge = home.get_cart_badge_count()
        assert badge == 1, f"Cart badge should show 1, got {badge}"

    @pytest.mark.ui
    @allure.story("Cart")
    def test_add_multiple_products_to_cart(self, logged_in_home):
        """Verify adding multiple products accumulates in cart."""
        home = logged_in_home
        names = home.get_product_names()[:3]

        for name in names:
            home.add_product_to_cart(name)

        assert home.get_cart_badge_count() == 3

    @pytest.mark.ui
    @allure.story("Cart")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_cart_contains_added_items(self, logged_in_home, page):
        """Verify cart page shows the items that were added."""
        home = logged_in_home
        product_name = home.get_product_names()[0]

        home.add_product_to_cart(product_name)
        home.go_to_cart()

        cart = CartPage(page)
        assert cart.is_loaded()
        assert product_name in cart.get_item_names()

    @pytest.mark.ui
    @allure.story("Cart")
    def test_remove_item_from_cart(self, logged_in_home, page):
        """Verify removing an item from the cart."""
        home = logged_in_home
        product_name = home.get_product_names()[0]

        home.add_product_to_cart(product_name)
        home.go_to_cart()

        cart = CartPage(page)
        cart.remove_item(product_name)

        assert cart.get_item_count() == 0

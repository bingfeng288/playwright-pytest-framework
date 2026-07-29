"""
Home/Inventory Page Object for SauceDemo application.
Encapsulates product listing, filtering, and navigation interactions.
"""
import allure
from pages.base_page import BasePage
from utils.logger import logger


class HomePage(BasePage):
    """Page Object for the SauceDemo inventory/home page."""

    # Locators
    TITLE = ".title"
    PRODUCT_ITEMS = ".inventory_item"
    PRODUCT_NAMES = ".inventory_item_name"
    PRODUCT_PRICES = ".inventory_item_price"
    BTN_ADD_TO_CART = "[data-test^='add-to-cart']"
    BTN_REMOVE = "[data-test^='remove']"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"
    SORT_DROPDOWN = ".product_sort_container"
    BURGER_MENU = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"
    HEADER = ".header_container"

    def is_loaded(self) -> bool:
        """Check if the home page is fully loaded."""
        self.wait_for_selector(self.TITLE)
        return self.is_visible(self.TITLE)

    def get_page_title(self) -> str:
        """Get the page header title text."""
        return self.get_text(self.TITLE)

    def get_product_count(self) -> int:
        """Get the number of products displayed."""
        return self.count_elements(self.PRODUCT_ITEMS)

    def get_product_names(self) -> list:
        """Get all product names on the page."""
        locator = self.get_locator(self.PRODUCT_NAMES)
        return locator.all_text_contents()

    def get_product_prices(self) -> list:
        """Get all product prices as strings."""
        locator = self.get_locator(self.PRODUCT_PRICES)
        return locator.all_text_contents()

    @allure.step("Add product to cart: {product_name}")
    def add_product_to_cart(self, product_name: str):
        """Add a specific product to the cart by name."""
        # Find the product item containing the name, then click its add button
        item = self.page.locator(
            f".inventory_item:has-text('{product_name}') {self.BTN_ADD_TO_CART}"
        )
        item.click()
        logger.info(f"Added to cart: {product_name}")
        return self

    @allure.step("Remove product from cart: {product_name}")
    def remove_product_from_cart(self, product_name: str):
        """Remove a specific product from the cart."""
        item = self.page.locator(
            f".inventory_item:has-text('{product_name}') {self.BTN_REMOVE}"
        )
        item.click()
        return self

    def get_cart_badge_count(self) -> int:
        """Get the number shown on the cart badge."""
        if not self.is_visible(self.CART_BADGE):
            return 0
        return int(self.get_text(self.CART_BADGE))

    @allure.step("Sort products by: {option}")
    def sort_products(self, option: str):
        """Sort products using the dropdown. Options: az, za, lohi, hilo."""
        self.page.select_option(self.SORT_DROPDOWN, option)
        self.page.wait_for_timeout(500)  # Wait for re-render
        return self

    @allure.step("Navigate to cart")
    def go_to_cart(self):
        """Click the cart icon to navigate to cart page."""
        self.click(self.CART_LINK, "cart icon")
        return self

    @allure.step("Logout")
    def logout(self):
        """Perform logout via burger menu."""
        self.click(self.BURGER_MENU, "burger menu")
        self.click(self.LOGOUT_LINK, "logout link")
        return self

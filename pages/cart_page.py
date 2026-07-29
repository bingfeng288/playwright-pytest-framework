"""
Cart Page Object for SauceDemo application.
Encapsulates cart review, checkout initiation, and item management.
"""
import allure
from pages.base_page import BasePage
from utils.logger import logger


class CartPage(BasePage):
    """Page Object for the SauceDemo shopping cart page."""

    # Locators
    TITLE = ".title"
    CART_ITEMS = ".cart_item"
    ITEM_NAMES = ".inventory_item_name"
    ITEM_PRICES = ".inventory_item_price"
    BTN_REMOVE = "[data-test^='remove']"
    BTN_CHECKOUT = "#checkout"
    BTN_CONTINUE = "#continue-shopping"

    def is_loaded(self) -> bool:
        """Check if cart page is loaded."""
        self.wait_for_selector(self.TITLE)
        return "Your Cart" in self.get_text(self.TITLE)

    def get_item_count(self) -> int:
        """Get number of items in cart."""
        return self.count_elements(self.CART_ITEMS)

    def get_item_names(self) -> list:
        """Get names of all items in cart."""
        locator = self.get_locator(self.ITEM_NAMES)
        return locator.all_text_contents()

    @allure.step("Remove item from cart: {item_name}")
    def remove_item(self, item_name: str):
        """Remove a specific item from the cart."""
        item = self.page.locator(
            f".cart_item:has-text('{item_name}') {self.BTN_REMOVE}"
        )
        item.click()
        return self

    @allure.step("Proceed to checkout")
    def checkout(self):
        """Click checkout button."""
        self.click(self.BTN_CHECKOUT, "checkout button")
        return self

    @allure.step("Continue shopping")
    def continue_shopping(self):
        """Click continue shopping button."""
        self.click(self.BTN_CONTINUE, "continue shopping")
        return self

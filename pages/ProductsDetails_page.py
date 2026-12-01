

from playwright.sync_api import Page, expect

class ProductDetailsPage:

    def __init__(self, page):
        self.page = page

    def verify_product_details(self, expected_details):

        # Step 1: Capture the product name
        actual_name = self.page.locator(
            "[data-test='inventory-item-name']"
        ).inner_text().strip()

        # Step 2: Capture the product price
        actual_price = self.page.locator(
            "[data-test='inventory-item-price']"
        ).inner_text().strip()

        # Step 3: Capture the product description
        actual_description = self.page.locator(
            "[data-test='inventory-item-desc']"
        ).inner_text().strip()

        # Step 4: Verify the product name
        assert actual_name == expected_details["name"], (
            f"Product name mismatch. "
            f"Expected: {expected_details['name']}, "
            f"Actual: {actual_name}"
        )

        # Step 5: Verify the product price
        assert actual_price == expected_details["price"], (
            f"Product price mismatch. "
            f"Expected: {expected_details['price']}, "
            f"Actual: {actual_price}"
        )

        # Step 6: Verify the product description
        assert actual_description == expected_details["description"], (
            f"Product description mismatch. "
            f"Expected: {expected_details['description']}, "
            f"Actual: {actual_description}"
        )
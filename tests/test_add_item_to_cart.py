# tests/test_cart.py
import re
import allure
from playwright.sync_api import expect
from config import BASE_URL


@allure.feature("Cart")
def test_add_item_to_cart(logged_in_page):
    page = logged_in_page
    page.goto(f"{BASE_URL}inventory.html")

    with allure.step("Add backpack to cart"):
        page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()

    with allure.step("Verify badge shows 1"):
        expect(page.locator(".shopping_cart_badge")).to_have_text("1")
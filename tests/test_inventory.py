import re

import allure
from playwright.sync_api import expect

from config import BASE_URL


@allure.feature("Inventory")
@allure.story("Inventory page displays products")
def test_inventory_page_has_items(logged_in_page):
    """Проверяет, что на странице товаров отображаются все 6 товаров."""
    page = logged_in_page

    with allure.step("Open inventory page"):
        page.goto(f"{BASE_URL}inventory.html")
        expect(page).to_have_url(re.compile(r".*/inventory\.html"))

    with allure.step("Verify 6 inventory items are displayed"):
        expect(page.locator(".inventory_item")).to_have_count(6)

    with allure.step("Verify each item has name, price and 'Add to cart' button"):
        items = page.locator(".inventory_item")
        for i in range(items.count()):
            item = items.nth(i)
            expect(item.locator(".inventory_item_name")).to_be_visible()
            expect(item.locator(".inventory_item_price")).to_be_visible()
            expect(item.locator('button[id^="add-to-cart"]')).to_be_visible()
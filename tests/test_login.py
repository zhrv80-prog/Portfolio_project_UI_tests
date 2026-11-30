# tests/test_login.py
import re
import allure
from playwright.sync_api import expect
from config import username, password
from helpers.auth_helper import login_via_ui


@allure.feature("Login")
def test_login_success(clean_page):
    login_via_ui(clean_page, username(), password())
    expect(clean_page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(clean_page.locator(".inventory_item")).to_have_count(6)
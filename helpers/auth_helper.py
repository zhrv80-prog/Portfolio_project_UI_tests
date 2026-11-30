"""Вспомогательные функции для аутентификации на saucedemo.com."""
from pathlib import Path

from playwright.sync_api import Page, expect

from config import BASE_URL


def login_via_ui(page: Page, username: str, password: str) -> None:
    """
    Логинит пользователя через UI saucedemo.com.

    Используется:
    - В тестах логина (как тест).
    - В фикстуре logged_in_page (для остальных тестов).
    """
    page.goto(BASE_URL)
    page.locator('[data-test="username"]').fill(username)
    page.locator('[data-test="password"]').fill(password)
    page.locator('[data-test="login-button"]').click()
    page.wait_for_url("**/inventory.html")
    expect(page.locator(".inventory_item").first).to_be_visible()
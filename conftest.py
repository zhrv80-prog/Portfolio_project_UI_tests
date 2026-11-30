"""Общие фикстуры проекта."""
import pytest

from config import username, password
from helpers.auth_helper import login_via_ui


@pytest.fixture(scope="function")
def clean_page(browser):
    """
    Чистая страница (без логина) — для тестов логина.

    Каждый тест получает новый контекст и новую страницу.
    """
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def logged_in_page(browser):
    """
    Страница с логином (через UI) — для остальных тестов.

    Каждый тест получает новый контекст и новую страницу.
    Логин выполняется в setup, контекст закрывается в teardown.
    """
    context = browser.new_context()
    page = context.new_page()
    login_via_ui(page, username(), password())
    yield page
    context.close()
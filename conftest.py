import pytest
from playwright.sync_api import Page

import requests
from config.config import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD


@pytest.fixture
def browser_page(page: Page):
    yield page

@pytest.fixture
def admin_session():
    session = requests.Session()

    login_response = session.post(
        f"{BASE_URL}/login",
        json={
            "username": ADMIN_USERNAME,
            "password": ADMIN_PASSWORD,
        },
    )

    assert login_response.status_code == 200

    yield session

    session.close()
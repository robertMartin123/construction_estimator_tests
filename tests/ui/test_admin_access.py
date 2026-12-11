from config.config import BASE_URL
from playwright.sync_api import expect


def test_unauthenticated_user_redirected_from_admin(browser_page):
    browser_page.goto(f"{BASE_URL}/frontend/admin.html")

    expect(browser_page).to_have_url(
        f"{BASE_URL}/frontend/login.html"
    )
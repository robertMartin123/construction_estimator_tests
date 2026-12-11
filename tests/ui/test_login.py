
import pytest
from config.config import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD
from playwright.sync_api import expect


def test_successful_login(browser_page):
    browser_page.goto(f"{BASE_URL}/frontend/login.html")

    browser_page.locator("#username").fill(ADMIN_USERNAME)
    browser_page.locator("#password").fill(ADMIN_PASSWORD)

    browser_page.locator("button[type='submit']").click()

    expect(browser_page).to_have_url(f"{BASE_URL}/frontend/index.html")


@pytest.mark.parametrize(
    "password",
    [
        "wrong_password",
        "incorrect123",
        "invalid_pass",
    ],
)
def test_login_with_invalid_password(browser_page, password):
    browser_page.goto(f"{BASE_URL}/frontend/login.html")

    browser_page.locator("#username").fill(ADMIN_USERNAME)
    browser_page.locator("#password").fill(password)

    browser_page.locator("button[type='submit']").click()

    expect(browser_page).to_have_url(f"{BASE_URL}/frontend/login.html")
    expect(browser_page.locator("#message")).to_have_text(
        "Invalid username or password"
    )

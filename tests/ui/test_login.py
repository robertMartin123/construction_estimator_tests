from config.config import BASE_URL


def test_login_page_loads(browser_page):
    browser_page.goto(f"{BASE_URL}/frontend/login.html")

    assert browser_page.title() == "Admin Login"
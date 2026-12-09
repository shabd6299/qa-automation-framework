from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com"


def test_valid_login(page: Page):
    page.goto(BASE_URL)
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    expect(page).to_have_url(f"{BASE_URL}/inventory.html")


def test_invalid_login(page: Page):
    page.goto(BASE_URL)
    page.fill("#user-name", "wrong_user")
    page.fill("#password", "wrong_pass")
    page.click("#login-button")
    expect(page.locator("[data-test='error']")).to_be_visible()


def test_add_to_cart(page: Page):
    page.goto(BASE_URL)
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.click("#add-to-cart-sauce-labs-backpack")
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
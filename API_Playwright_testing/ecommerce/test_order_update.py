from utils.api_utils import APIUtil
from playwright.sync_api import Playwright, expect

def test_login_app(context, playwright:Playwright):
    token_creation = APIUtil()
    context["response"] = token_creation.create_order(playwright)

def test_orders(context, playwright:Playwright):
    response = context["response"]
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # login
    page.goto("https://rahulshettyacademy.com/client")
    page.locator("#userEmail").fill("fazil@gmail.com")
    page.locator("#userPassword").fill("Fazil@123")
    page.locator("#login").click()

    #Go to Orders
    page.get_by_role("button", name="ORDERS").click()
    order_id = response["orders"][0]
    order = page.locator("tr").filter(has_text=order_id)
    order.get_by_role("button", name="View").click()
    expect(page.get_by_text("Thank you for Shopping With Us")).to_be_visible()
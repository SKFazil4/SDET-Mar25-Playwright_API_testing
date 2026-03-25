from playwright.sync_api import Page, expect, Playwright
from ecommerce.utils.api_utils import APIUtil

def intercept_request(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=69c3a0a0f86ba51a6525b6fb")

def test_req_interception(page:Page):
    page.goto("https://rahulshettyacademy.com/client")
    # read the steps using route and intercept response
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_request)

    # login
    page.locator("#userEmail").fill("fazil@gmail.com")
    page.locator("#userPassword").fill("Fazil@123")
    page.locator("#login").click()

    # go to orders page
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button",name="View").first.click()
    expect(page.get_by_text("You are not authorize to view this order")).to_be_visible()

def test_session_based_login(playwright: Playwright):
    api_util = APIUtil()
    token = api_util.get_token(playwright)

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.add_init_script(f"""localStorage.setItem('token','{token}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.wait_for_timeout(3000)

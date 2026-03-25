from playwright.sync_api import Page

response = {
    "data": [],
    "message": "No Orders"
}

def intercept_response(route):
    route.fulfill(
        json = response
    )

def test_response_change(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    # read the steps using route and intercept response
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)

    #login
    page.locator("#userEmail").fill("fazil@gmail.com")
    page.locator("#userPassword").fill("Fazil@123")
    page.locator("#login").click()


    #go to orders page
    page.get_by_role("button", name="ORDERS").click()
    order_text = page.locator(".mt-4").text_content()
    print(order_text)

    page.wait_for_timeout(3000)

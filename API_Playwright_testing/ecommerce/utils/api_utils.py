from playwright.sync_api import Playwright

user_credentials = {
    "userEmail": "fazil@gmail.com",
    "userPassword": "Fazil@123"
}

create_order = {
    "orders": [
        {
            "country": "India",
            "productOrderedId": "6960eac0c941646b7a8b3e68"
        }
    ]
}
class APIUtil:
    def get_token(self, playwright:Playwright):
        request = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = request.post(url="/api/ecom/auth/login", data=user_credentials)
        assert response.ok
        return response.json()["token"]

    def create_order(self, playwright:Playwright):
        request = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = request.post(url="/api/ecom/order/create-order", data=create_order, headers={"Content-Type":"application/json","Authorization":self.get_token(playwright)})
        return response.json()

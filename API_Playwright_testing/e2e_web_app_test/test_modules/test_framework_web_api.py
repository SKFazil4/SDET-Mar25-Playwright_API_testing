import json
import pytest
from playwright.sync_api import expect
from page_object.loginPage import LoginPage

with open('e2e_web_app_test/data/credentials.json') as p:
    test_data = json.load(p)
    user_credentials_list = test_data["userCredentials"]


@pytest.mark.parametrize("user_credentials", user_credentials_list)
def test_e2e_web_api(create_browser, user_credentials):
    user_email = user_credentials["userEmail"]
    user_password = user_credentials["userPassword"]
    page = create_browser
    login = LoginPage(page)

    #Login Page
    login.navigate()
    dashboard = login.login(user_email, user_password)

    #Dashboard Page
    order = dashboard.navigate_to_orders()

    #Order Page
    order_detail = order.view_order_details()

    #Order Details Page
    order_detail.validate_order_detail()
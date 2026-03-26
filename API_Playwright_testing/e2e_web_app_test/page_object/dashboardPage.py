from .orderPage import OrderPage

class DashboardPage:
    def __init__(self, page):
        self.page = page

    def navigate_to_orders(self):
        self.page.get_by_role("button", name="ORDERS").click()
        order = OrderPage(self.page)
        return order
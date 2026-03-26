from .orderDetailPage import OrderDetailPage

class OrderPage:
    def __init__(self, page):
        self.page = page

    def view_order_details(self):
        self.page.get_by_role("button", name="View").first.click()
        order_detail = OrderDetailPage(self.page)
        return order_detail
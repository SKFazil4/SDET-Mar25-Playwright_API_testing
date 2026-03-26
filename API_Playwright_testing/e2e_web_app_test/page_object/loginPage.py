from .dashboardPage import DashboardPage

class LoginPage:
    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self, user_email, user_password):
        self.page.locator("#userEmail").fill(user_email)
        self.page.locator("#userPassword").fill(user_password)
        self.page.locator("#login").click()
        dashboard =  DashboardPage(self.page)
        return dashboard
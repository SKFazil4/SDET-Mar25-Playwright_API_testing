import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def user_credentials(request):
    return request.params

@pytest.fixture(scope="function")
def create_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()

import pytest
from playwright.sync_api import Page, expect
from config.config import config
from api_client import api_client
from base import CommonTestBase

class BaseTest(CommonTestBase):
    @pytest.fixture(scope="function")
    def browser_page(self, page: Page):
        self.page = page
        self.base_url = config.BASE_URL
        yield page
        # Add any teardown steps here if needed
    
    def navigate_to(self, path):
        self.page.goto(f"{config.BASE_URL}{path}")
        
    def open_home_page(self):
        self.navigate_to("")

    def check_page_title(self, title):
        expect(self.page).to_have_title(title)
        
    def assert_element_visible(self, selector):
        expect(self.page.locator(selector)).to_be_visible()
    
    def get_data(self):
        path = "/pub/static/version1695896754/frontend/Magento/luma/en_US/js-translation.json"
        response = api_client.get(endpoint=path)  # Example endpoint
        return response

    # Add more common test methods as needed

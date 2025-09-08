from playwright.sync_api import Page

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://magento.softwaretestingboard.com/what-is-new.html"
        
    def navigate(self):
        self.page.goto(self.url)
        
    def get_page_title(self):
        return self.page.title()

    # Add more methods for interacting with page elements as needed

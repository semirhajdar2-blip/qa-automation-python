from base_test import BaseTest

class TestUI(BaseTest):
    def test_home_page_title(self):
        self.open_home_page()
        self.check_page_title("Home Page")

    # Add more UI tests as needed

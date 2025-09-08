import pytest
import sys
import os
from playwright.sync_api import Page
from config.config import config

def pytest_sessionstart(session):
    """Configure headless mode at session start based on command line arguments"""
    # Check if API tests are being run
    test_files = []
    if hasattr(session.config, 'args') and session.config.args:
        test_files = [str(arg) for arg in session.config.args]
    
    # Also check sys.argv for test files
    all_args = sys.argv + test_files
    
    api_only = any('test_api.py' in arg for arg in all_args) and not any('test_ui.py' in arg for arg in all_args)
    
    if api_only:
        # Set environment variable and config for headless mode
        os.environ['PLAYWRIGHT_HEADLESS'] = 'true'
        session.config.option.headless = True
        session.config.option.headed = False
        print("🚀 API tests detected - configuring headless mode")

class CommonTestBase:
    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        self.page = page
        self.config = config

    def setup_method(self, method):
        pass

    def teardown_method(self, method):
        pass
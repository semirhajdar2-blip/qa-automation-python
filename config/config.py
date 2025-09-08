import os

class Config:
    BASE_URL = "https://magento.softwaretestingboard.com"
    TIMEOUT = 30000  # milliseconds
    HEADLESS = os.getenv('HEADLESS', 'false').lower() == 'true'
    BROWSER = os.getenv('BROWSER', 'chromium')

config = Config()
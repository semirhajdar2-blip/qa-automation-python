import requests
from config.config import config

class APIClient:
    def __init__(self):
        self.base_url = config.BASE_URL

    def get(self, endpoint="", params=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        response = requests.get(url, params=params, headers=headers)
        return response

api_client = APIClient()
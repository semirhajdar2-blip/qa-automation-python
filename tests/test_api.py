import pytest
from base_test import BaseTest

@pytest.mark.api
class TestAPI(BaseTest):
    def test_api_status(self):
        response = self.get_data()
        
        data = response.json()
        
        assert 'id' in data, "API response does not contain 'id' field"
        assert 'title' in data, "API response does not contain 'title' field"
        assert 'completed' in data, "API response does not contain 'completed' field"

    # Add more API tests as needed

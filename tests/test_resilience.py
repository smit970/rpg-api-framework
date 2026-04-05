from unittest.mock import patch
import pytest

endpoint = "/monsters/goblin"

@patch('requests.Session.get')
def test_mocked_response(mock_get, api_client):
    """Tests that the mocked response is returned correctly."""
    
    session, base_url = api_client
    
    # Force the mock to return 500 Internal Server Error
    mock_get.return_value.status_code = 500
    
    response = session.get(f"{base_url}{endpoint}")
    
    # Assert that the mocked status code is returned
    assert response.status_code == 500, f"Expected mocked status code 500, got {response.status_code}"
    
    # Assert that the mock was called 
    mock_get.assert_called_once()
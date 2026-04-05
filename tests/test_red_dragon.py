import pytest


endpoint = "monsters/adult-red-dragon"

def test_status_code_is_200(api_client):
    """Asserts the API is reachable and returns a success code."""
    session, base_url = api_client
    response = session.get(f"{base_url}{endpoint}")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

def test_response_is_json(api_client):
    """Asserts the server is returning the correct content type."""
    session, base_url = api_client
    response = session.get(f"{base_url}{endpoint}")
    content_type = response.headers.get('Content-Type')
    assert 'application/json' in content_type, "Response is not JSON"

def test_dragon_has_correct_attributes(api_client):
    """Asserts the payload contains specific keys and data types."""
    session, base_url = api_client
    response = session.get(f"{base_url}{endpoint}")
    
    data = response.json()
    
    # Asserting key existence and value
    assert data["index"] == "adult-red-dragon"
    # Asserting data types (crucial for AI QA later)
    assert isinstance(data["hit_points"], int), "hit_points should be an integer"
    assert isinstance(data["actions"], list), "actions should be a list"
import pytest

monster_data = [
    ("monsters/aboleth" , 200 , "Aboleth"),
    ("monsters/bandit-captain" , 200 , "Bandit Captain"),
    ("monsters/giant-spider" , 200 , "Giant Spider"),
]

test_names = [
    "verify_aboleth_endpoint",
    "verify_bandit_captain_endpoint", 
    "verify_giant_spider_endpoint"
]

@pytest.mark.parametrize("endpoint, expected_status, expected_name", monster_data, ids=test_names)
def test_monster_endpoints(api_client, endpoint, expected_status, expected_name):
    """Tests multiple monster endpoints for expected status codes and names."""
    session, base_url = api_client
    url = f"{base_url}{endpoint}"
    print(f"Testing URL: {url}")  # Debug print to verify the URL being tested
    response = session.get(f"{url}")
    assert response.status_code == expected_status, f"Expected {expected_status} for {endpoint}, got {response.status_code}"
    
    if response.status_code == 200:
        data = response.json()
        assert data["name"] == expected_name, f"Expected name '{expected_name}' for {endpoint}, got '{data['name']}'"
        assert "hit_points" in data, f"'hit_points' key is missing in response for {endpoint}"
        assert isinstance(data["armor_class"], list), f"'armor_class' should be a list for {endpoint}"

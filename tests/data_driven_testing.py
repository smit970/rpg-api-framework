import pytest




@pytest.mark.parametrize(
    
    "monster_index , expected_status" ,
    [
        
        ("adult-red-dragon", 200),
        ("goblin", 200 ),
        ("owlbear", 200),
        ("non-existent-monster", 404)
        
        
    ]
)
def test_monster_endpoints(api_client, monster_index, expected_status):
    """Tests multiple monster endpoints for expected status codes."""
    session, base_url = api_client
    url = f"{base_url}{monster_index}"
    response = session.get(f"{url}")
    assert response.status_code == expected_status, f"Expected {expected_status} for {monster_index}, got {response.status_code}"
import pytest
import requests

# This is our global target for the weekend
BASE_URL = "https://www.dnd5eapi.co/api/2014/"

@pytest.fixture(scope="session")
def api_client():
    """Yields a configured session and the base url for all tests."""
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    
    #Add token here
    #session.headers.update({Authorization":"Insert_Token_Here"})
    
    # We yield a tuple so tests have both the session and the URL root
    yield session, BASE_URL
    
    session.close()
import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL")

@pytest.fixture(scope="session")
def token(base_url):
    response = requests.post(f"{base_url}/auth",
    json={
        "username":os.getenv("BOOKER_USERNAME"),
        "password":os.getenv("BOOKER_PASSWORD"),
    },
    )
    assert response.status_code == 200
    return response.json()["token"]
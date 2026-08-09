import random

import pytest
import requests

from config import BASE_URL
from clients.pet_client import PetClient


@pytest.fixture
def pet_client():
    return PetClient(BASE_URL)

@pytest.fixture
def created_pet(pet_client):

    pet_data = {
        "id": random.randint(1_000_000, 9_999_999),
        "category": {
            "id": random.randint(1, 1000),
            "name": "dogs",
        },
        "name": "Frenchie",
        "photoUrls": [
            "https://example.com/dog.jpg",
        ],
        "tags": [
            {
                "id": random.randint(1, 1000),
                "name": "friendly",
            }
        ],
        "status": "available",
    }

    response = pet_client.add_pet(pet_data)
    assert response.status_code == 200

    created_pet_data = response.json()
    yield created_pet_data
    delete_response = pet_client.delete_pet(created_pet_data["id"])

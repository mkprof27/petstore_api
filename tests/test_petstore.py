import pytest
import random
import allure
from faker import Faker
from clients.pet_client import PetClient
from tests.petstore_cases import VALID_PET_PAIRWISE_CASES, INVALID_PET_CASES

@allure.epic("Petstore API")
@allure.feature("CRUD сценарий /pet")
@pytest.mark.regression
@pytest.mark.smoke
def test_petstore_crud(pet_client: PetClient):
    random_id = random.randint(1_000_000, 9_999_999)
    random_category_id = random.randint(1, 1000)
    random_tags_id = random.randint(1, 1000)

    pet_body = {
        "id": random_id,
        "category": {
            "id": random_category_id,
            "name": "dogs",
        },
        "name": "Frenchie",
        "photoUrls": [
            "https://example.com/dog.jpg",
        ],
        "tags": [
            {
                "id": random_tags_id,
                "name": "friendly",
            }
        ],
        "status": "available",
    }

    pet_id = pet_body["id"]
    pet_created = False

    try:
        with allure.step("Создание питомца"):
            response_created = pet_client.add_pet(pet_body)
            pet_created = True
            assert response_created.status_code == 200
            response_body_created = response_created.json()
            assert response_body_created["id"] == pet_id

        with allure.step("Получение питомца"):
            response_get = pet_client.find_pet(pet_id)

            assert response_get.status_code == 200
            response_body_get = response_get.json()
            assert response_body_get["id"] == pet_id

            fake_name = Faker("en_US").word()
            category_id_update = random.randint(1, 1000)
            random_tags_id_update = random.randint(1, 1000)

            pet_body_update = {
                "id": pet_id,
                "category": {
                    "id": category_id_update,
                    "name": fake_name,
                },
                "name": random.choice(["Four", "Five", "Six"]),
                "photoUrls": [
                    "https://example.com/dog.jpg",
                ],
                "tags": [
                    {
                        "id": random_tags_id_update,
                        "name": random.choice(["One", "Two", "Three"]),
                    }
                ],
                "status": random.choice(["available", "pending", "sold"])
            }

        with allure.step("Обновление питомца"):
            response_update = pet_client.update_pet(pet_body_update)
            assert response_update.status_code == 200
        with allure.step("Получение обновленного питомца"):
            response_get_updated = pet_client.find_pet(pet_id)
            assert response_get_updated.status_code == 200
            response_body_get_updated = response_get_updated.json()

            assert response_body_get_updated["id"] == pet_id
            assert response_body_get_updated["name"] == pet_body_update["name"]
            assert response_body_get_updated["category"] == pet_body_update["category"]
            assert response_body_get_updated["tags"] == pet_body_update["tags"]
            assert response_body_get_updated["status"] == pet_body_update["status"]

        with allure.step("Удаление питомца"):
            response_delete = pet_client.delete_pet(pet_id)
            assert response_delete.status_code == 200
            response_body_delete = response_delete.json()
            assert response_body_delete["message"] == str(pet_id)
            assert response_body_delete["code"] == 200
        with allure.step("Поиск удаленного питомца"):
            response_get_deleted = pet_client.find_pet(pet_id)
            assert response_get_deleted.status_code == 404

            pet_created = False

    finally:
        if pet_created:
            pet_client.delete_pet(pet_id)

@allure.epic("Petstore API")
@allure.feature("Создание питомца позитив")
@allure.title("Успешное создание питомца — {param_id}")
@pytest.mark.regression
@pytest.mark.parametrize(
    "name,status,category_name,tag_name",
    VALID_PET_PAIRWISE_CASES,
)
def test_create_pet_valid_pairwise(
    pet_client,
    name,
    status,
    category_name,
    tag_name,
):

    random_id = random.randint(1_000_000, 9_999_999)
    random_category_id = random.randint(1, 1000)
    random_tags_id = random.randint(1, 1000)

    payload = {
        "id": random_id,
        "category": {
            "id": random_category_id,
            "name": category_name,
        },
        "name": name,
        "photoUrls": [
            "https://example.com/dog.jpg",
        ],
        "tags": [
            {
                "id": random_tags_id,
                "name": tag_name,
            }
        ],
        "status": status,
    }

    try:
        response = pet_client.add_pet(payload)

        assert response.status_code == 200

        response_body = response.json()

        assert response_body["name"] == payload["name"]
        assert response_body["status"] == payload["status"]
        assert response_body["photoUrls"] == payload["photoUrls"]
        assert response_body["category"] == payload["category"]
        assert response_body["tags"] == payload["tags"]

    finally:
        pet_client.delete_pet(random_id)

@allure.epic("Petstore API")
@allure.feature("Создание питомца негатив")
@allure.title("Отклонение невалидных данных — {param_id}")
@pytest.mark.parametrize(
    "name,status,category_name,tag_name,expected_status",
    INVALID_PET_CASES,
)
def test_create_pet_invalid(
    pet_client,
    name,
    status,
    category_name,
    tag_name,
    expected_status,
):
    random_id = random.randint(1_000_000, 9_999_999)
    random_category_id = random.randint(1, 1000)
    random_tags_id = random.randint(1, 1000)

    payload = {
        "id": random_id,
        "category": {
            "id": random_category_id,
            "name": category_name,
        },
        "name": name,
        "photoUrls": [
            "https://example.com/dog.jpg",
        ],
        "tags": [
            {
                "id": random_tags_id,
                "name": tag_name,
            }
        ],
        "status": status,
    }

    try:
        response = pet_client.add_pet(payload)

        assert response.status_code == expected_status
    finally:
        pet_client.delete_pet(random_id)
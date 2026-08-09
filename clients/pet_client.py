import requests


class PetClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.pet_endpoint = "/pet"

    def add_pet(self, pet_data):
        url = f"{self.base_url}{self.pet_endpoint}"
        return requests.post(url=url,json=pet_data)

    def update_pet(self, pet_data):
        url = f"{self.base_url}{self.pet_endpoint}"
        return requests.put(url=url,json=pet_data)

    def delete_pet(self, pet_id):
        url = f"{self.base_url}{self.pet_endpoint}/{pet_id}"
        return requests.delete(url=url)

    def find_pet(self, pet_id):
        url = f"{self.base_url}{self.pet_endpoint}/{pet_id}"
        return requests.get(url=url)
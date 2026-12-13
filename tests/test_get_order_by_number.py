import requests
from faker import Faker
import random
import json
import allure


class TestGetOrderByNumber:

    fake = Faker(locale="ru_RU")

    @allure.title('Проверка получения заказа по его номеру')
    @allure.description('Проверка, что при получении заказа приходят верные код и текст ответа')    
    def test_get_order_by_number_success(self):
        # Предусловие: создаем заказ
        payload = {
                    "firstName": self.fake.first_name(),
                    "lastName": self.fake.last_name(),
                    "address": self.fake.address(),
                    "metroStation": random.randint(0, 236),
                    "phone": self.fake.phone_number(),
                    "rentTime": random.randint(1, 7),
                    "deliveryDate": self.fake.date(),
                    "comment": "no comment",
                    "color": ["BLACK"]
                }
        
        payload_string = json.dumps(payload)

        track = requests.post('https://qa-scooter.education-services.ru/api/v1/orders', data=payload_string).json()['track']
        response = requests.get(f'https://qa-scooter.education-services.ru/api/v1/orders/track?t={track}')
        assert response.status_code == 200
        assert response.json()["order"]["id"] is not None

    @allure.title('Попытка получения заказа по несуществующему номеру')
    @allure.description('Проверка невозможности получения заказа, приходят верные код и текст ответа')
    def test_get_order_by_no_exist_number(self):
        response = requests.get(f'https://qa-scooter.education-services.ru/api/v1/orders/track?t=0')
        assert response.status_code == 404
        assert response.json()["message"] == "Заказ не найден"

    @allure.title('Попытка получения заказа без номера')
    @allure.description('Проверка невозможности получения заказа, приходят верные код и текст ответа')
    def test_get_order_without_number(self):
        response = requests.get(f'https://qa-scooter.education-services.ru/api/v1/orders/track')
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"
        
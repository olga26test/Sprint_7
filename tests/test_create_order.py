import requests
import pytest
import json
from faker import Faker
import random
import allure


class TestCreateOrder:

    fake = Faker(locale="ru_RU")

    @allure.title('Проверка успешного создания заказа с параметром color')
    @allure.description('Проверка, что при разных значениях в параметре color приходят верные код и текст ответа')
    @pytest.mark.parametrize('color', [["BLACK"], ["GREY"], ["BLACK", "GREY"], [], None, [""]])
    def test_create_order_with_different_color_success(self, color):

        payload = {
            "firstName": self.fake.first_name(),
            "lastName": self.fake.last_name(),
            "address": self.fake.address(),
            "metroStation": random.randint(1, 235),
            "phone": self.fake.phone_number(),
            "rentTime": random.randint(1, 7),
            "deliveryDate": self.fake.date(),
            "comment": "no comment",
            "color": color
        }

        payload_string = json.dumps(payload)
        # создаем заказ
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/orders', data=payload_string)
        # проверяем код ответа
        assert response.status_code == 201
        # проверяем, что тело ответа содержит track
        assert response.json()['track']

    @allure.title('Проверка успешного создания заказа без параметра color')
    @allure.description('Проверка, что при отсутствии параметра color приходят верные код и текст ответа')
    def test_create_order_without_color_success(self):

        payload = {
            "firstName": self.fake.first_name(),
            "lastName": self.fake.last_name(),
            "address": self.fake.address(),
            "metroStation": random.randint(1, 235),
            "phone": self.fake.phone_number(),
            "rentTime": random.randint(1, 7),
            "deliveryDate": self.fake.date(),
            "comment": "no comment",
        }

        payload_string = json.dumps(payload)
        # создаем заказ
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/orders', data=payload_string)
        assert response.status_code == 201
        assert response.json()['track']

import requests
import pytest
import json
from faker import Faker
import random
from constants import *
import allure


class TestCreateOrder:

    fake = Faker(locale="ru_RU")

    @allure.title('Проверка успешного создания заказа с параметром color')
    @allure.description('Проверка, что при разных значениях в параметре color приходят верные код и текст ответа')
    @pytest.mark.parametrize('color', [["BLACK"], ["GREY"], ["BLACK", "GREY"], [], None, [""]])
    def test_create_order_with_different_color_success(self, color):
        # Генерируем параметры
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
        with allure.step('Создаем заказ'):
            response = requests.post(BASE_URL+ORDER_ENDPOINT, data=payload_string)
        # Проверяем код ответа
        assert response.status_code == 201
        # Проверяем, что тело ответа содержит track
        assert response.json()['track']


    @allure.title('Проверка успешного создания заказа без параметра color')
    @allure.description('Проверка, что при отсутствии параметра color приходят верные код и текст ответа')
    def test_create_order_without_color_success(self):
        # Генерируем параметры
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
        with allure.step('Создаем заказ'):
            response = requests.post(BASE_URL+ORDER_ENDPOINT, data=payload_string)
        assert response.status_code == 201
        assert response.json()['track']

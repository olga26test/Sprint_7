import requests
from constants import *
import allure


class TestAcceptOrder():

    @allure.title('Проверка приема заказа курьером')
    @allure.description('Проверка, что при успешном приеме заказа приходят верные код и текст ответа')
    def test_accept_order_success(self, registration, order):
        # Предусловие: создаем курьера (в фикстуре registration)
        # Предусловие: создаем заказ (в фикстуре order)
        with allure.step('Принимаем заказ созданным курьером'):
            response = requests.put(f'{BASE_URL}{ACCEPT_ENDPOINT}/{order}?courierId={registration}')
        assert response.status_code == 200
        assert response.text == '{"ok":true}'

    @allure.title('Проверка приема заказа без id заказа')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_without_id(self):
        with allure.step('Пытаемся принять заказ без id заказа'):
            response = requests.put(f'{BASE_URL}{ACCEPT_ENDPOINT}/ ')
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска" 

    @allure.title('Проверка приема заказа с несуществующим id заказа')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_with_no_exist_id(self, registration):
        # Предусловие: создаем курьера (в фикстуре registration)
        with allure.step('Пытаемся принять заказ с несуществующим id заказа'):
            response = requests.put(f'{BASE_URL}{ACCEPT_ENDPOINT}/0?courierId={registration}')
        assert response.status_code == 404
        assert response.json()["message"] == "Заказа с таким id не существует" 

    @allure.title('Проверка приема заказа без id курьера')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_without_courierId(self, order):
        # Предусловие: создаем заказ (в фикстуре order)
        with allure.step('Пытаемся принять заказ без id курьера'):
            response = requests.put(f'{BASE_URL}{ACCEPT_ENDPOINT}/{order}')
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска" 

    @allure.title('Проверка приема заказа с несуществующим id курьера')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_with_no_exist_courierId(self, order):
        # Предусловие: создаем заказ (в фикстуре order)
        with allure.step('Пытаемся принять заказ с несуществующим id курьера'):
            response = requests.put(f'{BASE_URL}{ACCEPT_ENDPOINT}/{order}?courierId=0')
        assert response.status_code == 404
        assert response.json()["message"] == "Курьера с таким id не существует" 

    @allure.title('Проверка приема заказа, который уже принят ранее')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_already_in_work(self, registration, order):
        # Предусловие: создаем курьера (в фикстуре registration)
        # Предусловие: создаем заказ (в фикстуре order)
        with allure.step('Принимаем заказ новым курьером'):
            response = requests.put(f'{BASE_URL}{ACCEPT_ENDPOINT}/{order}?courierId={registration}')
        with allure.step('Пытаемся принять уже принятый заказ'):
            response = requests.put(f'{BASE_URL}{ACCEPT_ENDPOINT}/{order}?courierId={registration}')
        assert response.status_code == 409
        assert response.json()["message"] == "Этот заказ уже в работе"

import requests
import pytest
from constants import *
import allure


class TestOrdersList:

    @allure.title('Проверка получения списка без указания id курьера')
    @allure.description('Проверка, что возвращаются заказы без id курьера, приходят верные код и текст ответа')
    @pytest.mark.parametrize('params', ['nearestStation=["1", "2"]', 'limit=5&page=0', 'limit=10&page=0&nearestStation=["110"]'])
    def test_order_list_without_courier_success(self, params):   
        with allure.step('Получаем список заказов, не принятых курьерами'):
            response = requests.get(f'{BASE_URL}{ORDER_ENDPOINT}?{params}')        
        assert response.status_code == 200
        assert response.json()['orders']
        assert response.json()['orders'][0]["courierId"] is None

    @allure.title('Проверка получения списка с указанием id курьера')
    @allure.description('Проверка, что возвращаются заказы для переданного id курьера, приходят верные код и текст ответа')
    def test_order_with_courier_success(self, registration, order):
        # Предусловие: регистрируем нового курьера (в фикстуре registration)
        # Предусловие: создаем новый заказ (в фикстуре order)
        with allure.step('Принимаем заказ зарегистрированным курьером'):
            requests.put(f'{BASE_URL}{ACCEPT_ENDPOINT}/{order}?courierId={registration}')      
        with allure.step('Получаем список заказов зарегистрированного курьера'):
            response = requests.get(f'{BASE_URL}{ORDER_ENDPOINT}?courierId={registration}')
        assert response.status_code == 200
        assert response.json()['orders'][0]['courierId'] == registration

    @allure.title('Попытка получения списка для несуществующего курьера')
    @allure.description('Проверка, что список не возвращается, приходят верные код и текст ответа')
    def test_order_list_with_no_exist_courierId(self):
        with allure.step('Пытаемся получить список несуществующего курьера'):
            response = requests.get(f'{BASE_URL}{ORDER_ENDPOINT}?courierId=0')
        assert response.status_code == 404
        assert response.json()["message"] == "Курьер с идентификатором 0 не найден"

    @allure.title('Попытка получения списка для удаленного курьера')
    @allure.description('Проверка, что список не возвращается, приходят верные код и текст ответа')
    def test_order_list_with_deleted_courierId(self, registration):
        # Предусловие: регистрируем нового курьера (в фикстуре registration)
        with allure.step('Удаляем созданного курьера'):
            requests.delete(f'{BASE_URL}{COURIER_ENDPOINT}/{registration}')      
        with allure.step('Пытаемся получить список удаленного курьера'):
            response = requests.get(f'{BASE_URL}{ORDER_ENDPOINT}?courierId={registration}')
        assert response.status_code == 404
        assert response.json()["message"] == f"Курьер с идентификатором {registration} не найден"

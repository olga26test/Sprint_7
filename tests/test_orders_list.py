import requests
import pytest
from generate_data import RegisterNewCourier
import allure


class TestOrdersList:

    @allure.title('Проверка получения списка без указания id курьера')
    @allure.description('Проверка, что возвращаются заказы без id курьера, приходят верные код и текст ответа')
    @pytest.mark.parametrize('params', ['nearestStation=["1", "2"]', 'limit=5&page=0', 'limit=10&page=0&nearestStation=["110"]'])
    def test_order_list_without_courier_success(self, params):
        
        # получаем список заказов, не принятых курьерами
        response = requests.get(f'https://qa-scooter.education-services.ru/api/v1/orders?{params}')
        assert response.status_code == 200
        assert response.json()['orders']
        assert response.json()['orders'][0]["courierId"] is None

    @allure.title('Проверка получения списка с указанием id курьера')
    @allure.description('Проверка, что возвращаются заказы для переданного id курьера, приходят верные код и текст ответа')
    def test_order_with_courier_success(self):

        reg = RegisterNewCourier()
        # Предусловие 1: регистрируем нового курьера
        login_pass = reg.register_new_courier_and_return_login_password()
        payload = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        id_courier = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload).json()['id']

        # Предусловие 2: создаем новый заказ
        id_order = reg.create_order_and_return_id()

        # Предусловие 3: принимаем заказ зарегистрированным курьером
        requests.put(f'https://qa-scooter.education-services.ru/api/v1/orders/accept/{id_order}?courierId={id_courier}')
        
        # получаем список заказов зарегистрированного курьера
        response = requests.get(f'https://qa-scooter.education-services.ru/api/v1/orders?courierId={id_courier}')
        assert response.status_code == 200
        assert response.json()['orders'][0]['courierId'] == id_courier
    
        # Постусловие: удаляем заведенного курьера
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')


    @allure.title('Попытка получения списка для несуществующего курьера')
    @allure.description('Проверка, что список не возвращается, приходят верные код и текст ответа')
    def test_order_list_with_no_exist_courierId(self):
        # пытаемся получить список несуществующего курьера
        response = requests.get('https://qa-scooter.education-services.ru/api/v1/orders?courierId=0')
        assert response.status_code == 404
        assert response.json()["message"] == "Курьер с идентификатором 0 не найден"


    @allure.title('Попытка получения списка для удаленного курьера')
    @allure.description('Проверка, что список не возвращается, приходят верные код и текст ответа')
    def test_order_list_with_deleted_courierId(self):

        reg = RegisterNewCourier()
        # Предусловие 1: регистрируем нового курьера
        login_pass = reg.register_new_courier_and_return_login_password()
        payload = {
            "login": login_pass[0],
            "password": login_pass[1]
        }
        # Предусловие 2: получаем id зарегистрированного курьера и удаляем его
        id_courier = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload).json()['id']
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')
        
        # пытаемся получить список удаленного курьера
        response = requests.get(f'https://qa-scooter.education-services.ru/api/v1/orders?courierId={id_courier}')
        assert response.status_code == 404
        assert response.json()["message"] == f"Курьер с идентификатором {id_courier} не найден"

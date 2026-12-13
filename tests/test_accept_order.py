import requests
from generate_data import RegisterNewCourier
import allure


class TestAcceptOrder:

    @allure.title('Проверка приема заказа курьером')
    @allure.description('Проверка, что при успешном приеме заказа приходят верные код и текст ответа')
    def test_accept_order_success(self):

        reg = RegisterNewCourier()
        # Предусловие 1: регистрируем нового курьера и получаем его id
        login_pass = reg.register_new_courier_and_return_login_password()
        payload = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        id_courier = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload).json()['id']

        # Предусловие 2: создаем заказ
        id_order = reg.create_order_and_return_id()

        # Принимаем заказ созданным курьером, проверяем статус-код ответа
        response = requests.put(f'https://qa-scooter.education-services.ru/api/v1/orders/accept/{id_order}?courierId={id_courier}')
        assert response.status_code == 200
        assert response.text == '{"ok":true}'

        # Постусловие: удаляем созданного курьера
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')


    @allure.title('Проверка приема заказа без id заказа')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_without_id(self):

        reg = RegisterNewCourier()
        # Предусловие 1: регистрируем нового курьера и получаем его id
        login_pass = reg.register_new_courier_and_return_login_password()
        payload = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        id_courier = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload).json()['id']

        # Пытаемся принять заказ без id заказа
        response = requests.put(f'https://qa-scooter.education-services.ru/api/v1/orders/accept/ ')
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска" 

        # Постусловие: удаляем созданного курьера
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')


    @allure.title('Проверка приема заказа с несуществующим id заказа')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_with_no_exist_id(self):

        reg = RegisterNewCourier()
        # Предусловие 1: регистрируем нового курьера и получаем его id
        login_pass = reg.register_new_courier_and_return_login_password()
        payload = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        id_courier = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload).json()['id']

        # Пытаемся принять заказ с несуществующим id заказа
        response = requests.put(f'https://qa-scooter.education-services.ru/api/v1/orders/accept/0?courierId={id_courier}')
        assert response.status_code == 404
        assert response.json()["message"] == "Заказа с таким id не существует" 

        # Постусловие: удаляем созданного курьера
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')


    @allure.title('Проверка приема заказа без id курьера')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_without_courierId(self):

        reg = RegisterNewCourier()
        # Предусловие 1: создаем заказ
        id_order = reg.create_order_and_return_id()

        # Пытаемся принять заказ без id курьера
        response = requests.put(f'https://qa-scooter.education-services.ru/api/v1/orders/accept/{id_order}')
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска" 


    @allure.title('Проверка приема заказа с несуществующим id курьера')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_with_no_exist_courierId(self):

        reg = RegisterNewCourier()
        # Предусловие 1: создаем заказ
        id_order = reg.create_order_and_return_id()

        # Пытаемся принять заказ с несуществующим id курьера
        response = requests.put(f'https://qa-scooter.education-services.ru/api/v1/orders/accept/{id_order}?courierId=0')
        assert response.status_code == 404
        assert response.json()["message"] == "Курьера с таким id не существует" 


    @allure.title('Проверка приема заказа, который уже принят ранее')
    @allure.description('Проверка, что нельзя принять заказ, приходят верные код и текст ответа')
    def test_accept_order_already_in_work(self):

        reg = RegisterNewCourier()

        # Предусловие 1: регистрируем нового курьера и получаем его id
        login_pass = reg.register_new_courier_and_return_login_password()
        payload = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        id_courier = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload).json()['id']

        # Предусловие 2: создаем заказ
        id_order = reg.create_order_and_return_id()

        # Предусловие 3: принимаем заказ новым курьером
        requests.put(f'https://qa-scooter.education-services.ru/api/v1/orders/accept/{id_order}?courierId={id_courier}')

        # Попытка принять уже принятый заказ
        response = requests.put(f'https://qa-scooter.education-services.ru/api/v1/orders/accept/{id_order}?courierId={id_courier}')
        assert response.status_code == 409
        assert response.json()["message"] == "Этот заказ уже в работе"

        # Постусловие: удаляем созданного курьера
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')

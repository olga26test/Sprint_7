import requests
from generate_data import RegisterNewCourier
import allure


class TestLoginCourier:

    @allure.title('Проверка успешной авторизации')
    @allure.description('Проверка, что при успешной авторизации приходят верные код и текст ответа')
    def test_login_courier_success(self):

        reg = RegisterNewCourier()
        # Предусловие: регистрируем нового курьера
        login_pass = reg.register_new_courier_and_return_login_password()
        payload = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        # авторизуемся созданным курьером
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload)
        id_courier = response.json()['id']
        assert response.status_code == 200
        assert id_courier is not None

        # Постусловие: возвращаем тестовые данные в исходное состояние: удаляем курьера
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')


    @allure.title('Попытка авторизоваться с несуществующим логином')
    @allure.description('Проверка невозможности авторизации, приходят верные код и текст ответа')
    def test_login_courier_with_wrong_login(self):

        reg = RegisterNewCourier()
        # Предусловие: регистрируем нового курьера
        login_pass = reg.register_new_courier_and_return_login_password()
        payload_wrong = {
            "login": "abc",
            "password": login_pass[1]
        }
        payload_right = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        # пытаемся авторизоваться созданным курьером c неверным логином
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload_wrong)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена" 

        # Постусловие: возвращаем тестовые данные в исходное состояние: определяем id курьера и удаляем его
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload_right)
        id_courier = response.json()['id']
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')  


    @allure.title('Попытка авторизоваться с неверным паролем')
    @allure.description('Проверка невозможности авторизации, приходят верные код и текст ответа')
    def test_login_courier_with_wrong_password(self):

        reg = RegisterNewCourier()
        # Предусловие: регистрируем нового курьера
        login_pass = reg.register_new_courier_and_return_login_password()
        payload_wrong = {
            "login": login_pass[0],
            "password": "abc"
        }
        payload_right = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        # пытаемся авторизоваться созданным курьером c неверным паролем
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload_wrong)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена" 

        # Постусловие: возвращаем тестовые данные в исходное состояние: определяем id курьера и удаляем его
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload_right)
        id_courier = response.json()['id']
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')  


    @allure.title('Попытка авторизоваться без логина')
    @allure.description('Проверка невозможности авторизации, приходят верные код и текст ответа')
    def test_login_courier_without_login(self):

        reg = RegisterNewCourier()
        # Предусловие: регистрируем нового курьера
        login_pass = reg.register_new_courier_and_return_login_password()
        payload_wrong = {
            "password": login_pass[1]
        }
        payload_right = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        # пытаемся авторизоваться созданным курьером без логина
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload_wrong)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа" 

        # Постусловие: возвращаем тестовые данные в исходное состояние: определяем id курьера и удаляем его
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload_right)
        id_courier = response.json()['id']
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}') 


    @allure.title('Попытка авторизоваться без пароля')
    @allure.description('Проверка невозможности авторизации, приходят верные код и текст ответа')
    def test_login_courier_without_password(self):

        reg = RegisterNewCourier()
        # Предусловие: регистрируем нового курьера
        login_pass = reg.register_new_courier_and_return_login_password()
        payload_wrong = {
            "login": login_pass[0]
        }
        payload_right = {
            "login": login_pass[0],
            "password": login_pass[1]
        }

        # пытаемся авторизоваться созданным курьером без пароля
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload_wrong)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа" 

        # Постусловие: возвращаем тестовые данные в исходное состояние: определяем id курьера и удаляем его
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload_right)
        id_courier = response.json()['id']
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}') 

import requests
from constants import *
import allure


class TestLoginCourier:

    @allure.title('Проверка успешной авторизации')
    @allure.description('Проверка, что при успешной авторизации приходят верные код и текст ответа')
    def test_login_courier_success(self, login):
        # Предусловие: регистрируем нового курьера и получаем логин и пароль (в фикстуре login)
        with allure.step('Авторизуемся созданным курьером'):
            response = requests.post(BASE_URL+LOGIN_ENDPOINT, data=login)        
        id_courier = response.json()['id']
        assert response.status_code == 200
        assert id_courier is not None

    @allure.title('Попытка авторизоваться с несуществующим логином')
    @allure.description('Проверка невозможности авторизации, приходят верные код и текст ответа')
    def test_login_courier_with_wrong_login(self, login):
        # Предусловие: регистрируем нового курьера и получаем логин и пароль (в фикстуре login)
        login["login"] = "abc"
        with allure.step('Пытаемся авторизоваться созданным курьером c неверным логином'):
            response = requests.post(BASE_URL+LOGIN_ENDPOINT, data=login)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена" 

    @allure.title('Попытка авторизоваться с неверным паролем')
    @allure.description('Проверка невозможности авторизации, приходят верные код и текст ответа')
    def test_login_courier_with_wrong_password(self, login):
        # Предусловие: регистрируем нового курьера и получаем логин и пароль (в фикстуре login)
        login["password"] = "abc"
        with allure.step('Пытаемся авторизоваться созданным курьером c неверным паролем'):
            response = requests.post(BASE_URL+LOGIN_ENDPOINT, data=login)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"  

    @allure.title('Попытка авторизоваться без логина')
    @allure.description('Проверка невозможности авторизации, приходят верные код и текст ответа')
    def test_login_courier_without_login(self, login):
        # Предусловие: регистрируем нового курьера и получаем логин и пароль (в фикстуре login)
        login["login"] = None
        with allure.step('Пытаемся авторизоваться созданным курьером без логина'):
            response = requests.post(BASE_URL+LOGIN_ENDPOINT, data=login)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа" 

    @allure.title('Попытка авторизоваться без пароля')
    @allure.description('Проверка невозможности авторизации, приходят верные код и текст ответа')
    def test_login_courier_without_password(self, login):
        # Предусловие: регистрируем нового курьера и получаем логин и пароль (в фикстуре login)
        login["password"] = None
        with allure.step('Пытаемся авторизоваться созданным курьером без пароля'):
            response = requests.post(BASE_URL+LOGIN_ENDPOINT, data=login)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа" 
 
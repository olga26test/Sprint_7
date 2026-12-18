import requests
from generate_data import RegisterNewCourier
import allure
from constants import *


class TestRegisterCourier:

    @allure.title('Проверка регистрации нового курьера')
    @allure.description('Проверка, что при успешной регистрации приходят верные код и текст ответа')
    def test_register_new_courier_success(length):
        reg = RegisterNewCourier()
        # Генерируем логин, пароль и имя курьера
        login = reg.generate_random_string(10)
        password = reg.generate_random_string(10)
        first_name = reg.generate_random_string(10)
        # Собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        } 
        # Отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
        response = requests.post(BASE_URL+COURIER_ENDPOINT, data=payload)
        # Проверям код и текст ответа
        assert response.status_code == 201
        assert response.text == '{"ok":true}'

        # Постусловие: возвращаем тестовые данные в исходное состояние: определяем id курьера и удаляем его
        response = requests.post(BASE_URL+LOGIN_ENDPOINT, data={"login": login, "password": password})
        id_courier = response.json()['id']
        requests.delete(f'{BASE_URL}{COURIER_ENDPOINT}/{id_courier}')
            
    @allure.title('Проверка невозможности регистрации одного и того же курьера дважды')
    def test_register_two_same_courier(self, login):
        # Предусловие: регистрируем нового курьера и получаем логин и пароль (в фикстуре login)
        # Пытаемся снова зарегистрировать этого же курьера
        response = requests.post(BASE_URL+COURIER_ENDPOINT, data=login)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title('Проверка невозможности регистрации без обязательного параметра login')
    def test_register_without_required_login(length):
        reg = RegisterNewCourier()
        # Генерируем пароль и имя курьера
        password = reg.generate_random_string(10)
        first_name = reg.generate_random_string(10)
        # Собираем тело запроса
        payload = {
            "password": password,
            "firstName": first_name
        } 
        # Пытаемся зарегистрироваться без логина
        response = requests.post(BASE_URL+COURIER_ENDPOINT, data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title('Проверка невозможности регистрации без обязательного параметра password')
    def test_register_without_required_password(length):
        reg = RegisterNewCourier()
        # Генерируем логин и имя курьера
        login = reg.generate_random_string(10)
        first_name = reg.generate_random_string(10)
        # Собираем тело запроса
        payload = {
            "login": login,
            "firstName": first_name
        } 
        # Пытаемся зарегистрироваться без пароля
        response = requests.post(BASE_URL+COURIER_ENDPOINT, data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

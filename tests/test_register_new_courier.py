import requests
from generate_data import RegisterNewCourier
import allure


class TestRegisterCourier:

    @allure.title('Проверка регистрации нового курьера')
    @allure.description('Проверка, что при успешной регистрации приходят верные код и текст ответа')
    def test_register_new_courier_success(length):

        reg = RegisterNewCourier()
        # генерируем логин, пароль и имя курьера
        login = reg.generate_random_string(10)
        password = reg.generate_random_string(10)
        first_name = reg.generate_random_string(10)

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        } 

        # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier', data=payload)
        # проверям код ответа
        assert response.status_code == 201
        assert response.text == '{"ok":true}'
        
        # Постусловие: возвращаем тестовые данные в исходное состояние: определяем id курьера и удаляем его
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data={"login": login,
                        "password": password})
        id_courier = response.json()['id']
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')
            

    @allure.title('Проверка невозможности регистрации одного и того же курьера дважды')
    def test_register_two_same_courier(self):

        reg = RegisterNewCourier()
        # регистрируем пользователя
        login_pass = reg.register_new_courier_and_return_login_password()
        
        # собираем тело запроса на основе возвращенных данных после создания пользователя
        payload = {
            "login": login_pass[0],
            "password": login_pass[1],
            "firstName": login_pass[2]
        } 
        
        # отправляем запрос на регистрацию этого же курьера
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier', data=payload)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

        # Постусловие: возвращаем тестовые данные в исходное состояние
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data={"login": login_pass[0],
                    "password": login_pass[1]})
        id_courier = response.json()['id']
        requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')

    @allure.title('Проверка невозможности регистрации без обязательного параметра login')
    def test_register_without_required_login(length):

        reg = RegisterNewCourier()
        # генерируем пароль и имя курьера
        password = reg.generate_random_string(10)
        first_name = reg.generate_random_string(10)

        # собираем тело запроса
        payload = {
            "password": password,
            "firstName": first_name
        } 

        # пытаемся зарегистрироваться без логина
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier', data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title('Проверка невозможности регистрации без обязательного параметра password')
    def test_register_without_required_password(length):

        reg = RegisterNewCourier()
        # генерируем логин и имя курьера
        login = reg.generate_random_string(10)
        first_name = reg.generate_random_string(10)

        # собираем тело запроса
        payload = {
            "login": login,
            "firstName": first_name
        } 

        # пытаемся зарегистрироваться без пароля
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier', data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

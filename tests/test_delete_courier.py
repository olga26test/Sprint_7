import requests
from generate_data import RegisterNewCourier
import allure


class TestDeleteCourier:

    @allure.title('Проверка удаления курьера')
    @allure.description('Проверка, что при успешном удалении курьера приходят верные код и текст ответа')
    def test_delete_courier_success(self):

        reg = RegisterNewCourier()
        # Предусловие: регистрируем нового курьера
        login_pass = reg.register_new_courier_and_return_login_password()
        payload = {
            "login": login_pass[0],
            "password": login_pass[1]
            }
    
        # авторизуемся созданным курьером, чтобы получить id курьера
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier/login', data=payload)
        id_courier = response.json()['id']
        # удаляем курьера, проверяем статус ответа   
        res_del = requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')
        assert res_del.status_code == 200
        assert res_del.text == '{"ok":true}'


    @allure.title('Проверка удаления курьера без id')
    @allure.description('Проверка, что невозможно удалить курьера, приходят верные код и текст ответа')
    def test_delete_courier_without_id(self):

        # пытаемся удалить курьера без id   
        res_del = requests.delete('https://qa-scooter.education-services.ru/api/v1/courier/')
        assert res_del.status_code == 404
        assert res_del.json()['message'] == "Not Found."


    @allure.title('Проверка невозможности удаления несуществующего курьера')
    @allure.description('Проверка, что невозможно удалить курьера, приходят верные код и текст ответа')
    def test_delete_no_exist_courier(self):

        # пытаемся удалить несуществующего курьера   
        res_del = requests.delete('https://qa-scooter.education-services.ru/api/v1/courier/0')
        assert res_del.status_code == 404
        assert res_del.json()['message'] == "Курьера с таким id нет."

    @allure.title('Проверка невозможности удаления уже удаленного курьера')
    @allure.description('Проверка, что невозможно удалить курьера, приходят верные код и текст ответа')
    def test_delete_deleted_courier(self):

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

        # пытаемся удалить уже удаленного курьера   
        res_del = requests.delete(f'https://qa-scooter.education-services.ru/api/v1/courier/{id_courier}')
        assert res_del.status_code == 404
        assert res_del.json()['message'] == "Курьера с таким id нет."

import requests
from constants import *
import allure


class TestDeleteCourier:

    @allure.title('Проверка удаления курьера')
    @allure.description('Проверка, что при успешном удалении курьера приходят верные код и текст ответа')
    def test_delete_courier_success(self, registration):
        # Предусловие: создаем курьера (в фикстуре registration)
        with allure.step('Удаляем курьера, проверяем статус и текст ответа'):   
            res_del = requests.delete(f'{BASE_URL}{COURIER_ENDPOINT}/{registration}')
        assert res_del.status_code == 200
        assert res_del.text == '{"ok":true}'


    @allure.title('Проверка удаления курьера без id')
    @allure.description('Проверка, что невозможно удалить курьера, приходят верные код и текст ответа')
    def test_delete_courier_without_id(self):
        with allure.step('Пытаемся удалить курьера без id'):   
            res_del = requests.delete(BASE_URL+COURIER_ENDPOINT)
        assert res_del.status_code == 404
        assert res_del.json()['message'] == "Not Found."


    @allure.title('Проверка невозможности удаления несуществующего курьера')
    @allure.description('Проверка, что невозможно удалить курьера, приходят верные код и текст ответа')
    def test_delete_no_exist_courier(self):
        with allure.step('Пытаемся удалить несуществующего курьера'):   
            res_del = requests.delete(f'{BASE_URL}{COURIER_ENDPOINT}/0')
        assert res_del.status_code == 404
        assert res_del.json()['message'] == "Курьера с таким id нет."

    @allure.title('Проверка невозможности удаления уже удаленного курьера')
    @allure.description('Проверка, что невозможно удалить курьера, приходят верные код и текст ответа')
    def test_delete_deleted_courier(self, registration):
        # Предусловие: создаем курьера (в фикстуре registration)
        with allure.step('Удаляем созданного курьера'):      
            requests.delete(f'{BASE_URL}{COURIER_ENDPOINT}/{registration}')
        with allure.step('Пытаемся удалить уже удаленного курьера'):   
            response = requests.delete(f'{BASE_URL}{COURIER_ENDPOINT}/{registration}')
        assert response.status_code == 404
        assert response.json()['message'] == "Курьера с таким id нет."

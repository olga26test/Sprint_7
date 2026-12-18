import requests
from constants import *
import allure


class TestGetOrderByNumber:

    @allure.title('Проверка получения заказа по его номеру')
    @allure.description('Проверка, что при получении заказа приходят верные код и текст ответа')    
    def test_get_order_by_number_success(self, track):
        # Предусловие: создаем заказ и полоучаем его трек (в фикстуре track)
        with allure.step('Получаем id заказа по его треку'):
            response = requests.get(f'{BASE_URL}{ORDER_BY_TRACK_ENDPOINT}?t={track}')    
        assert response.status_code == 200
        assert response.json()["order"]["id"] is not None

    @allure.title('Попытка получения заказа по несуществующему номеру')
    @allure.description('Проверка невозможности получения заказа, приходят верные код и текст ответа')
    def test_get_order_by_no_exist_number(self):
        with allure.step('Пытаемся получить id заказа по несуществующему треку'):
            response = requests.get(f'{BASE_URL}{ORDER_BY_TRACK_ENDPOINT}?t=0')
        assert response.status_code == 404
        assert response.json()["message"] == "Заказ не найден"

    @allure.title('Попытка получения заказа без номера')
    @allure.description('Проверка невозможности получения заказа, приходят верные код и текст ответа')
    def test_get_order_without_number(self):
        with allure.step('Пытаемся получить id заказа без номера'):
            response = requests.get(f'{BASE_URL}{ORDER_BY_TRACK_ENDPOINT}')
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"
        
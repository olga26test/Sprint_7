import requests
import random
import string
import json
from faker import Faker


class RegisterNewCourier:

    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    def generate_random_string(self, length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # метод регистрации нового курьера возвращает список из логина и пароля
    # если регистрация не удалась, возвращает пустой список
    def register_new_courier_and_return_login_password(self):
    
        # создаём список, чтобы метод мог его вернуть
        login_pass = []

        # генерируем логин, пароль и имя курьера
        login = self.generate_random_string(10)
        password = self.generate_random_string(10)
        first_name = self.generate_random_string(10)

        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
        response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier', data=payload)

        # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
        if response.status_code == 201:
            login_pass.append(login)
            login_pass.append(password)
            login_pass.append(first_name)

        # возвращаем список
        return login_pass


    fake = Faker(locale="ru_RU")   

    # метод создает заказ и возвращает его Id
    def create_order_and_return_id(self):
        payload = {
                    "firstName": self.fake.first_name(),
                    "lastName": self.fake.last_name(),
                    "address": self.fake.address(),
                    "metroStation": random.randint(0, 236),
                    "phone": self.fake.phone_number(),
                    "rentTime": random.randint(1, 7),
                    "deliveryDate": self.fake.date(),
                    "comment": "no comment",
                    "color": ["BLACK"]
                }
        
        payload_string = json.dumps(payload)

        track = requests.post('https://qa-scooter.education-services.ru/api/v1/orders', data=payload_string).json()['track']

        id_order = requests.get(f'https://qa-scooter.education-services.ru/api/v1/orders/track?t={track}')
        return id_order.json()["order"]["id"]
    
import pytest
import requests
from generate_data import RegisterNewCourier
from constants import *


@pytest.fixture(scope='class')
# @pytest.fixture()
def registration():
    reg = RegisterNewCourier()
    login_pass = reg.register_new_courier_and_return_login_password()
    payload = {
        "login": login_pass[0],
        "password": login_pass[1]
    }   
    id_courier = requests.post(BASE_URL+LOGIN_ENDPOINT, data=payload).json()['id'] 
    yield id_courier
    # Постусловие: удаляем созданного курьера
    response = requests.delete(f'{BASE_URL}{COURIER_ENDPOINT}/{id_courier}')

@pytest.fixture(scope='class')
def login():
    reg = RegisterNewCourier()
    login_pass = reg.register_new_courier_and_return_login_password()
    payload = {
        "login": login_pass[0],
        "password": login_pass[1]
    }
    id_courier = requests.post(BASE_URL+LOGIN_ENDPOINT, data=payload).json()['id'] 
    yield payload
    response = requests.delete(f'{BASE_URL}{COURIER_ENDPOINT}/{id_courier}')

@pytest.fixture()
def order():
    ord = RegisterNewCourier()
    id_order = ord.create_order_and_return_id()
    return id_order

@pytest.fixture()
def track():
    ord = RegisterNewCourier()
    track = ord.create_order_and_return_track()
    return track

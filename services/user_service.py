import allure
from .api_client import APIClient
from data import REGISTER_URL, LOGIN_URL
from helpers.generators import generate_email, generate_password


class UserService:
    @staticmethod
    @allure.step("User registration")
    def create_user(params=None):
        if params is None:
            params = UserService.generate_user_data()
        response, status_code = APIClient.post(REGISTER_URL, data=params)
        return response, status_code, params['email'], params['password']

    @staticmethod
    def generate_user_data():
        email = generate_email()
        password = generate_password()
        return {
            "email": email,
            "password": password,
            "submitPassword": password
        }

    @staticmethod
    @allure.step("Authorization of previously created user")
    def login_user(params):
        response, status_code = APIClient.post(LOGIN_URL, data=params)
        return response, status_code
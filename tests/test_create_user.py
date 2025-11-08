import allure
from services.user_service import UserService
from data import ERROR_MESSAGES


class TestCreateUser:

    @allure.title("Create user")
    def test_create_user(self):
        response, status_code, email, password = UserService.create_user()
        assert status_code == 201

    @allure.title("Create user with same email")
    def test_create_user_with_the_same_email(self):
        response, status_code, email, password = UserService.create_user()
        params_create = {
            "email": email,
            "password": password
        }
        response, status_code, email, password = UserService.create_user(params_create)
        assert status_code == 400 and response["message"] == ERROR_MESSAGES["email_already_used"]
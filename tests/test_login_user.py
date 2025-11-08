import allure
from services.user_service import UserService


class TestLoginUser:

    @allure.title("Successful user login")
    def test_login_user(self, create_user_fixture):
        email, password = create_user_fixture
        params = {
            "email": email,
            "password": password
        }
        response, status_code = UserService.login_user(params)

        assert status_code == 201
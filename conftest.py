import pytest
from services.user_service import UserService


@pytest.fixture()
def create_user_fixture():
    response, status_code, email, password = UserService.create_user()
    assert status_code in [200, 201], f"Registration failed with status code {status_code}: {response}"
    return email, password


@pytest.fixture()
def login_user_fixture(create_user_fixture):
    email, password = create_user_fixture
    params = {
        "email": email,
        "password": password
    }
    response, status_code = UserService.login_user(params)
    access_token = response["token"]["access_token"]
    return email, password, access_token


@pytest.fixture()
def second_user_fixture():
    response, status_code, email, password = UserService.create_user()
    assert status_code in [200, 201], f"Registration failed with status code {status_code}: {response}"

    params = {
        "email": email,
        "password": password
    }
    response, status_code = UserService.login_user(params)
    access_token = response["token"]["access_token"]
    return email, password, access_token

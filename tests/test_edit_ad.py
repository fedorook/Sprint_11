import allure
from services.ad_service import AdService
from services.user_service import UserService
from data import ad_data, ad_data_edit_fields, ERROR_MESSAGES


class TestEditAd:


    @allure.title("Edit advertisement by authorized user")
    def test_edit_own_ad_of_user(self, login_user_fixture):
        email, login, access_token = login_user_fixture
        headers = {
            'Authorization': f'Bearer {access_token}'
        }
        files = AdService.convert_json_to_format_data(ad_data)
        response, status_code, id_ad = AdService.create_ad(headers, files)
        files = AdService.convert_json_to_format_data(ad_data_edit_fields)
        response, status_code = AdService.edit_ad(headers, files, id_ad)

        assert status_code == 200


    @allure.title("Edit advertisement created by another user")
    def test_edit_ad_of_another_user(self, login_user_fixture, second_user_fixture):
        email_1, login, access_token_1 = login_user_fixture
        headers_1 = {
            'Authorization': f'Bearer {access_token_1}'
        }
        files_1 = AdService.convert_json_to_format_data(ad_data)
        response, status_code, id_ad = AdService.create_ad(headers_1, files_1)

        email_2, password_2, access_token_2 = second_user_fixture
        headers_2 = {
            'Authorization': f'Bearer {access_token_2}'
        }
        files_2 = AdService.convert_json_to_format_data(ad_data_edit_fields)
        response, status_code = AdService.edit_ad(headers_2, files_2, id_ad)
        assert status_code == 401 and response["message"] == ERROR_MESSAGES["no_permission_to_edit"]
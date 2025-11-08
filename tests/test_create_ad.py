import allure
from services.ad_service import AdService
from data import ad_data


class TestCreateAd:

    @allure.title("Create advertisement by authorized user")
    def test_create_ad(self, login_user_fixture):
        email, login, access_token = login_user_fixture
        headers = {
            'Authorization': f'Bearer {access_token}'
        }
        files = AdService.convert_json_to_format_data(ad_data)
        response, status_code, id_ad = AdService.create_ad(headers, files)
        assert status_code == 201
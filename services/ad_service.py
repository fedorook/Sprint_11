import allure
from .api_client import APIClient
from data import CREATE_AD_URL, EDIT_AD_URL, DELETE_URL


class AdService:
    @staticmethod
    @allure.step("Create advertisement")
    def create_ad(headers, files):
        response, status_code = APIClient.post(CREATE_AD_URL, headers=headers, files=files)
        id_ad = response["id"]
        return response, status_code, id_ad

    @staticmethod
    @allure.step("Edit advertisement")
    def edit_ad(headers, files, id_ad):
        response, status_code = APIClient.patch(f'{EDIT_AD_URL}{id_ad}', headers=headers, files=files)
        return response, status_code

    @staticmethod
    @allure.step("Delete advertisement")
    def delete_ad(headers, id_ad):
        response, status_code = APIClient.delete(f'{DELETE_URL}/{id_ad}', headers=headers)
        return response, status_code

    @staticmethod
    def convert_json_to_format_data(data):
        return APIClient.convert_json_to_format_data(data)
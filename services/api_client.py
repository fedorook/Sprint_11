import requests
from data import BASE_URL


class APIClient:
    @staticmethod
    def post(endpoint, data=None, files=None, headers=None):
        response = requests.post(f'{BASE_URL}{endpoint}', data=data, files=files, headers=headers)
        return response.json(), response.status_code

    @staticmethod
    def patch(endpoint, data=None, files=None, headers=None):
        response = requests.patch(f'{BASE_URL}{endpoint}', data=data, files=files, headers=headers)
        return response.json(), response.status_code

    @staticmethod
    def delete(endpoint, data=None, files=None, headers=None):
        response = requests.delete(f'{BASE_URL}{endpoint}', data=data, files=files, headers=headers)
        return response.json(), response.status_code

    @staticmethod
    def convert_json_to_format_data(data):
        return {key: (None, str(value)) for key, value in data.items()}
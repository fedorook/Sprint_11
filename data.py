# API Configuration
BASE_URL = 'https://qa-desk.stand.praktikum-services.ru/api/'

# API Endpoints
REGISTER_URL = 'signup'
LOGIN_URL = 'signin'
CREATE_AD_URL = 'create-listing'
EDIT_AD_URL = 'update-offer/'
DELETE_URL = 'listings/'

# Error Messages
ERROR_MESSAGES = {
    "email_already_used": "Почта уже используется",
    "no_permission_to_edit": "Оффер не найден или у вас нет прав на его редактирование"
}

# Test Data
ad_data = {
    "name": "MacBook Pro 13",
    "category": "Технологии",
    "condition": "Новый",
    "city": "Москва",
    "description": "Latest MacBook Pro with M2 chip, 16GB RAM, 512GB SSD",
    "price": "150000"
}

ad_data_edit_fields = {
    "name": "Guitar Lessons",
    "category": "Хобби",
    "condition": "Б/У",
    "city": "Москва",
    "description": "Professional guitar lessons for beginners and advanced students",
    "price": "2000"
}
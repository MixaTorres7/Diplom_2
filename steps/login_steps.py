from data.user_data import get_user_for_login
from allure import step
from routes.routes import Routes
import requests


class AuthSteps:
    def __init__(self):
        self.login_endpoint = Routes().LOGIN_USER

    @step('Авторизация пользователя')
    def authorize_user(self, user=None):
        if user is None:
            user = get_user_for_login()
        url = Routes().BASE_URL + self.login_endpoint
        response = requests.post(url=url, json=user)
        return response

    @step('Получение токена пользователя из ответа')
    def get_user_token(self, user=None):
        response = self.authorize_user(user)
        response_json = response.json()
        token = response_json.get('accessToken')
        return token

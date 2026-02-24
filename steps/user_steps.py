from data.user_data import get_user_for_register
from steps.login_steps import AuthSteps
from allure import step
from utils import authorization_header
from routes.routes import Routes
import requests


class UserSteps:
    def __init__(self):
        self.route_register_user = Routes().REGISTER_USER
        self.route_delete_user = Routes().DELETE_USER

    @step('Запрос токена у сервера')
    def get_token(self):
        response = AuthSteps().authorize_user()
        data = response.json()
        if not response.ok or "accessToken" not in data:
            raise RuntimeError(f"Не удалось получить токен: {response.status_code} {data}")
        return data["accessToken"]

    @step('Регистрация пользователя')
    def register_user(self, user=None):
        if user is None:
            user = get_user_for_register()
        url = Routes().BASE_URL + self.route_register_user
        response = requests.post(url=url, json=user)
        return response

    @step('Удаление пользователя')
    def delete_user(self, token=None):
        if token is None:
            token = self.get_token()
        headers = authorization_header(token)
        url = Routes().BASE_URL + self.route_delete_user
        response = requests.delete(url=url, headers=headers)
        return response

    @step('Обновление данных пользователя')
    def update_user(self, user=None, token=None):
        if user is None:
            user = get_user_for_register()
        if token is None:
            token = self.get_token()
        headers = authorization_header(token)
        url = Routes().BASE_URL + Routes().EDIT_USER
        response = requests.patch(url=url, json=user, headers=headers)
        return response

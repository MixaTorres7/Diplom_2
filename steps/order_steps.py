from allure import step
from utils import authorization_header
from steps.login_steps import AuthSteps
from data.order_data import get_order_with_ingredients
from routes.routes import Routes
import requests


class OrderSteps:
    def __init__(self):
        self.order_route = Routes().GET_ORDERS
        self.order_data = get_order_with_ingredients()

    @step('Создание заказа')
    def make_an_order(self, order_data=None, token=None):
        if order_data is None:
            order_data = self.order_data
        if token is None:
            token = AuthSteps().get_user_token()
        headers = authorization_header(token)
        url = Routes().BASE_URL + self.order_route
        response = requests.post(url=url, json=order_data, headers=headers)
        return response

    @step('Просмотр заказов пользователя')
    def get_user_orders(self, token=None):
        if token is None:
            token = AuthSteps().get_user_token()
        headers = authorization_header(token)
        url = Routes().BASE_URL + self.order_route
        response = requests.get(url=url, headers=headers)
        return response

from data.user_data import get_user_for_register
import allure
from data.order_data import get_empty_ingredients, get_fake_ingredients, INGREDIENT_BUN_ID
import pytest


@allure.suite('Тесты на работу с заказами')
class TestOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_make_an_order_with_authorization(self, order_steps, assertions, create_and_delete_user_for_test):
        make_an_order = order_steps.make_an_order()
        assert make_an_order.ok
        order = make_an_order.json().get('order', {})
        if 'owner' in order:
            user_data = get_user_for_register()
            assert order['owner']['name'] == user_data['name']
        assert order.get('number') or order.get('_id')

    @allure.title("Создание заказа без авторизации")
    @pytest.mark.xfail(reason="Создание заказа успешно происходит без авторизации")
    def test_make_an_order_without_authorization(self, order_steps):
        make_an_order_without_token = order_steps.make_an_order(token='fake_token')
        assert make_an_order_without_token.status_code == 401
        assert make_an_order_without_token.json()['message'] == 'You should be authorised'



    @allure.title("Создание заказа с ингредиентами")
    def test_make_an_order_with_ingredients(self, order_steps, create_and_delete_user_for_test):
        make_an_order_with_ingredients = order_steps.make_an_order()
        assert make_an_order_with_ingredients.ok
        assert INGREDIENT_BUN_ID in make_an_order_with_ingredients.text

    @allure.title("Создание заказа без ингредиентов")
    def test_make_an_order_without_ingredients(self, order_steps, create_and_delete_user_for_test):
        empty_data = get_empty_ingredients()
        order_data_for_request = empty_data
        make_an_order_without_ingredients = order_steps.make_an_order(order_data=order_data_for_request)
        assert make_an_order_without_ingredients.status_code == 400
        assert make_an_order_without_ingredients.json()['message'] == 'Ingredient ids must be provided'

    @allure.title("Создание заказа с несуществующим ID ингредиента")
    def test_make_an_order_with_fake_ingredient_id(self, order_steps, create_and_delete_user_for_test):
        fake_data = get_fake_ingredients()
        order_data_for_request = fake_data
        make_order_with_fake_ingredient_id = order_steps.make_an_order(order_data=order_data_for_request)
        assert make_order_with_fake_ingredient_id.status_code == 500

    @allure.title("Получение собственных заказов с авторизацией")
    def test_get_user_orders_with_authorization(self, order_steps, assertions, create_and_delete_user_for_test):
        make_an_order_to_check = order_steps.make_an_order()
        assert make_an_order_to_check.ok
        get_orders = order_steps.get_user_orders()
        assertions.created_id_equal_requested_id(make_an_order_to_check, get_orders)
        assert get_orders.ok

    @allure.title("Получение собственных заказов  без авторизации")
    def test_get_user_orders_without_authorization(self, order_steps,):
        get_orders_without_token = order_steps.get_user_orders(token='fake_token')
        assert get_orders_without_token.status_code == 401
        assert get_orders_without_token.json()['message'] == 'You should be authorised'

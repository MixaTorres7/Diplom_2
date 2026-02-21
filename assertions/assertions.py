from allure import step


class Assertions:
    @step('Проверка равенства ID при создании заказа и ID при запросе просмотра заказов')
    def created_id_equal_requested_id(self, id_created, id_requested):
        created_order_id = id_created.json()['order']['_id']
        requested_order_id = id_requested.json()['orders'][0]['_id']
        assert created_order_id == requested_order_id

    @step('Проверка имени в заказе с тестовым именем')
    def check_name_in_order_with_name_in_test_data(self, name_in_order, name_in_test_data):
        name_in_order = name_in_order.json()['order']['owner']['name']
        assert name_in_order == name_in_test_data

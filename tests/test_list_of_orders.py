import allure
from methods.order_methods import OrdersMethods

class TestOrderList:

    @allure.title('Тест получения списка заказов')
    def test_get_order_list(self):
        order_list = OrdersMethods.get_order_list()
        assert order_list.status_code == 200 and "orders" in order_list.json()
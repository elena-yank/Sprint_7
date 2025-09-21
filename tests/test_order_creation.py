import allure
import pytest

from data import scooter_color
from generators import generate_order_creation_body
from methods.order_methods import OrdersMethods


class TestCreateOrder:

    @allure.title('Тест на успешное создание заказа')
    @pytest.mark.parametrize("color", scooter_color)
    def test_create_order(self,color):
        order = OrdersMethods.create_order(generate_order_creation_body(color))

        assert order.status_code == 201 and "track" in order.json()
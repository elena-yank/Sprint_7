import pytest

from generators import generate_courier_creation_body
from methods.courier_methods import CourierMethods


@pytest.fixture
def generate_courier_data():
    courier_body = generate_courier_creation_body()
    login = courier_body['login']
    password = courier_body['password']
    yield [courier_body, login, password]
    courier_id = CourierMethods.get_courier_id( login, password)
    CourierMethods.delete_courier(courier_id)

@pytest.fixture
def cleanup_order():
    order_tracks = []
    def register_order_track(order_track):
        order_tracks.append(order_track)
    yield register_order_track
    for order_track in order_tracks:
        OrderCreationMethod.cancel_order(order_track)
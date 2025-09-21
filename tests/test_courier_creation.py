import allure
from generators import generate_courier_creation_body
from methods.courier_methods import CourierMethods

class TestCourierCreation:

    @allure.title('Тест на успешное создание курьера')
    def test_successful_courier_creation(self, generate_courier_data):
        courier = CourierMethods.create_courier(generate_courier_data[0])
        assert courier.status_code == 201 and courier.json() == { "ok": True }

    @allure.title('Тест на ошибку при попытке создания двух одинаковых курьеров')
    def test_duplicate_courier_creation_failure(self, generate_courier_data):
        courier1 = CourierMethods.create_courier(generate_courier_data[0])
        courier2 = CourierMethods.create_courier(generate_courier_data[0])
        assert courier1.status_code == 201 and courier2.status_code == 409 and courier2.json().get("message") == "Этот логин уже используется. Попробуйте другой."

    @allure.title('Тест на ошибку при попытке создания курьеров с одинаковыми логинами')
    def test_duplicate_login_courier_creation_failure(self, generate_courier_data):
        courier1 = CourierMethods.create_courier(generate_courier_data[0])
        body2 = generate_courier_creation_body()
        body2["login"] = generate_courier_data[1]
        courier2 = CourierMethods.create_courier(body2)
        assert courier1.status_code == 201 and courier2.status_code == 409 and courier2.json().get(
            "message") == "Этот логин уже используется. Попробуйте другой."

    @allure.title('Тест на ошибку при попытке создания курьера без логина')
    def test_courier_creation_without_login_failure(self):
        courier_body = generate_courier_creation_body()
        courier_body.pop("login")
        courier = CourierMethods.create_courier(courier_body)
        assert courier.status_code == 400 and courier.json().get(
            "message") == "Недостаточно данных для создания учетной записи"

    @allure.title('Тест на ошибку при попытке создания курьера без пароля')
    def test_courier_creation_without_password_failure(self):
        courier_body = generate_courier_creation_body()
        courier_body.pop("password")
        courier = CourierMethods.create_courier(courier_body)
        assert courier.status_code == 400 and courier.json().get(
            "message") == "Недостаточно данных для создания учетной записи"
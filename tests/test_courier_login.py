import random
import allure
from generators import generate_courier_creation_body
from methods.courier_methods import CourierMethods

class TestCourierLogin:

    @allure.title('Тест на успешную авторизацию курьера')
    def test_courier_login_successful(self, generate_courier_data):
        CourierMethods.create_courier(generate_courier_data[0])
        courier_login = CourierMethods.login_courier(generate_courier_data[1],generate_courier_data[2])
        assert courier_login.status_code == 200 and "id" in courier_login.json()

    @allure.title('Тест на ошибку при попытке авторизации под несуществующим пользователем')
    def test_invalid_user_login_failure(self):
        courier_body = generate_courier_creation_body()
        login = courier_body['login']
        password = courier_body['password']
        courier_login = CourierMethods.login_courier(login,password)
        assert (courier_login.status_code == 404
                and courier_login.json().get("message") == "Учетная запись не найдена")

    @allure.title('Тест на ошибку при попытке авторизации без заполнения обязательного поля логин')
    def test_courier_login_without_login_failure(self, generate_courier_data):
        CourierMethods.create_courier(generate_courier_data[0])
        courier_login = CourierMethods.login_courier(None, generate_courier_data[2])
        assert (courier_login.status_code == 400
                and courier_login.json().get("message") == "Недостаточно данных для входа")

    @allure.title('Тест на ошибку при попытке авторизации без обязательного заполнения поля пароль')
    def test_courier_login_without_password_failure(self, generate_courier_data):
        CourierMethods.create_courier(generate_courier_data[0])
        courier_login = CourierMethods.login_courier(generate_courier_data[1],None)
        assert (courier_login.status_code == 400
                and courier_login.json().get("message") == "Недостаточно данных для входа")

    @allure.title('Тест на получение ошибки при авторизации с неверным паролем')
    def test_courier_login_wrong_password_failure(self, generate_courier_data):
        CourierMethods.create_courier(generate_courier_data[0])
        courier_login = CourierMethods.login_courier(generate_courier_data[1], random.randint(1000, 9999))
        assert (courier_login.status_code == 404
                and courier_login.json().get("message") == "Учетная запись не найдена")
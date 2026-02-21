import pytest
from steps.user_steps import UserSteps
from steps.login_steps import AuthSteps
from steps.order_steps import OrderSteps
from assertions.assertions import Assertions
from data.user_data import get_user_for_register


@pytest.fixture
def delete_user_after_run_test(user_steps, login_steps):
    yield
    login_response = login_steps.authorize_user()
    if login_response.ok:
        data = login_response.json()
        if "accessToken" in data:
            user_steps.delete_user(token=data["accessToken"])


@pytest.fixture
def create_and_delete_user_for_test(user_steps, login_steps):
    user_steps.register_user()
    yield
    login_response = login_steps.authorize_user()
    if login_response.ok:
        data = login_response.json()
        if "accessToken" in data:
            user_steps.delete_user(token=data["accessToken"])


@pytest.fixture
def prepare_test_user():
    user = get_user_for_register().copy()
    user["email"] = 'mikhail.volkov.nonexisting@yandex.ru'
    return user


@pytest.fixture
def user_steps():
    return UserSteps()


@pytest.fixture
def login_steps():
    return AuthSteps()


@pytest.fixture
def order_steps():
    return OrderSteps()


@pytest.fixture
def assertions():
    return Assertions()


@pytest.fixture
def user_without_email():
    valid_user = get_user_for_register().copy()
    valid_user.pop("email")
    return valid_user

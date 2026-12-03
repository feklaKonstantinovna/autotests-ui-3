import pytest


@pytest.fixture(autouse=True)  # Запускается на каждый автотест
def send_analytics_data():
    print('[AUTOUSE] отправляем данные в сервис аналитики')


@pytest.fixture(scope='session')  # Запускается 1 раз на всю  сессию
def settings():
    print('[SESSION  ] инициализируем навтройки автотестов')


@pytest.fixture(scope='class')  # Запускается 1 раз на  класс
def user():
    print('[CLASS] создаем данные пользователя 1 раз на тестовый класс')


@pytest.fixture(scope='function')
def browser():
    print('[FUNCTION] открываем данн ые на каждый автотест')


class TestUserFlow:
    def test_user_can_login(self, settings, user, browser):
        ...

    def test_user_can_create_courses(self, settings, user, browser ):
        ...

class TestAccountFlow:
     def test_user_account(self):
         ...


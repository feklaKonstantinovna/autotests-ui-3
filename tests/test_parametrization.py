import pytest
from _pytest.fixtures import SubRequest


@pytest.mark.parametrize('number', [1, 2, 3, -1])
def test_numbers(number):
    assert number > 0


@pytest.mark.parametrize('number,expected', [(1, 1), (2, 4), (3, 9)])
def test_numbers_positive(number, expected):
    assert number ** 2 == expected


@pytest.mark.parametrize('browser', ['chrome', 'firefox', 'webkit'])
@pytest.mark.parametrize('os', ('macos', 'windows', 'darwin', 'linux'))
def test_multiplication_of_numbers(os: str, browser: str):
    assert len(os + browser) > 0


@pytest.fixture(params=['chrome', 'firefox', 'webkit'])
def browser(request):
    return request.param


def test_open_browser(browser: str):
    print(f"Opening {browser}")


@pytest.mark.parametrize("user", ["Alice", "Zara"])
class TestOperations:
    @pytest.mark.parametrize("account", ["Credit card", "Debit card"])
    def test_user_with_operations(self, user: str, account: str):
        print(f"User with operations: {user}")

    def test_user_without_operations(self, user: str):
        print(f"User without operations: {user}")


users = {
    '+79065307281': 'User with money on bank account',
    '+79065307291': 'User without money on bank account',
    '+79065307481': 'User with operations on bank accoun'
}


@pytest.mark.parametrize('phone_number', users.keys(), ids=lambda phone_number: f'{phone_number}: {users[phone_number]}')
def test_identifiers(phone_number: str):
    ...

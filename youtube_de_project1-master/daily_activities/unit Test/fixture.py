import pytest

# Define a fixture
@pytest.fixture(autouse = True)
def setup():
    print('\nSetup')


def test1(setup):
    print("Executing test case 1")
    assert True


def test2(setup):
    print("Executing test 2")
    assert True

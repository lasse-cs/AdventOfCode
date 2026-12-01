import pytest

from dusty_shed import three_least_common, three_most_common


@pytest.fixture
def ids():
    return [
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ]


def test_three_most_common(ids):
    assert three_most_common(ids) == {76, 57, 43}


def test_three_least_common(ids):
    assert three_least_common(ids) == {45, 78, 55}

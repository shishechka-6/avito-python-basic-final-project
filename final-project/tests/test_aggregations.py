from src.aggregations import (
    count_records,
    max_value,
    mean_value,
    median_value,
    tops,
)


WINNERS = [
    {'name': 'Niels Bohr', 'age': 37},
    {'name': 'Marie Curie', 'age': 44},
    {'name': 'Dorothy Hodgkin', 'age': 54},
    {'name': 'Unknown', 'age': None},
]


def test_mean_value():
    assert mean_value(WINNERS, 'age') == 45


def test_median_value():
    assert median_value(WINNERS, 'age') == 44


def test_max_value():
    assert max_value(WINNERS, 'age') == 54


def test_count_records():
    assert count_records(WINNERS, 'age') == 3


def test_tops():
    oldest_two = tops(WINNERS, 'age', 2)
    assert oldest_two[0]['name'] == 'Dorothy Hodgkin'
    assert oldest_two[1]['name'] == 'Marie Curie'

from src.dataset_helpers import (
    aggregation,
    amount_missing,
    filter_records,
    group_by,
)

SCIENTISTS = [
    {'name': 'Niels Bohr', 'category': 'Physics',
     'gender': 'male', 'age': 37},
    {'name': 'Marie Curie', 'category': 'Chemistry',
     'gender': 'female', 'age': 44},
    {'name': 'Dorothy Hodgkin', 'category': 'Chemistry',
     'gender': 'female', 'age': 54},
    {'name': 'Albert Einstein', 'category': 'Physics',
     'gender': 'male', 'age': 42},
]


# filter_records

def test_filter_records():
    chemists = filter_records(SCIENTISTS, 'category', 'Chemistry')
    assert len(chemists) == 2
    assert chemists[0]['name'] == 'Marie Curie'
    assert chemists[1]['name'] == 'Dorothy Hodgkin'


# group_by

def test_group_by():
    by_category_gender = group_by(SCIENTISTS, ['category', 'gender'])
    expected_keys = {('Physics', 'male'), ('Chemistry', 'female')}
    assert set(by_category_gender.keys()) == expected_keys
    assert len(by_category_gender[('Physics', 'male')]) == 2


# aggregation

def test_aggregation():
    def oldest_age(records, field):
        ages = []
        for record in records:
            ages.append(record[field])
        return max(ages)

    by_category = group_by(SCIENTISTS, ['category'])
    oldest_by_category = aggregation(by_category, oldest_age, 'age')
    assert oldest_by_category == {('Physics',): 42, ('Chemistry',): 54}


# amount_missing

def test_amount_missing():
    winners = [
        {'name': 'Niels Bohr', 'country': 'Denmark'},
        {'name': 'Unknown', 'country': None},
    ]
    assert amount_missing(winners) == {'name': 0, 'country': 1}

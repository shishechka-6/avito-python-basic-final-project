from src.json_dict_processing import (
    create_processor,
    extract_nested_value,
    process_dictionary_with_config,
    process_list_of_dicts_with_config,
)


# extract_nested_value

def test_extract_nested_value_deep_path():
    raw_laureate = {'birth': {'place': {'city': 'Moscow'}}}
    city_path = ['birth', 'place', 'city']
    assert extract_nested_value(raw_laureate, city_path) == 'Moscow'


def test_extract_nested_value_missing_key():
    raw_laureate = {'gender': 'female'}
    assert extract_nested_value(raw_laureate, ['orgName']) is None


def test_extract_nested_value_missing_middle_key():
    raw_laureate = {'birth': {'date': '1867-11-07'}}
    country_path = ['birth', 'place', 'country']
    assert extract_nested_value(raw_laureate, country_path) is None


# process_dictionary_with_config

def test_process_dictionary_with_config_raw_values():
    raw_laureate = {'knownName': {'en': 'Sasha'}, 'gender': 'female'}
    test_config = {'name': ['knownName', 'en'], 'gender': ['gender']}
    flat_dict = process_dictionary_with_config(raw_laureate, test_config)
    assert flat_dict == {'name': 'Sasha', 'gender': 'female'}


def test_process_dictionary_with_config_function():
    raw_laureate = {'id': '4'}
    test_config = {'id': (['id'], int)}
    flat_dict = process_dictionary_with_config(raw_laureate, test_config)
    assert flat_dict == {'id': 4}


def test_process_dictionary_with_config_missing_value():
    raw_laureate = {}
    test_config = {'id': (['id'], int)}
    flat_dict = process_dictionary_with_config(raw_laureate, test_config)
    assert flat_dict == {'id': None}


# process_list_of_dicts_with_config

def test_process_list_of_dicts_with_config():
    raw_prizes = [{'awardYear': '1973'}, {'awardYear': '1981'}]
    prize_config = {'award_year': (['awardYear'], int)}
    processed = process_list_of_dicts_with_config(raw_prizes, prize_config)
    assert processed == [{'award_year': 1973}, {'award_year': 1981}]


# create_processor

def test_create_processor_one_dict():
    name_processor = create_processor({'name': ['knownName', 'en']})
    raw_laureate = {'knownName': {'en': 'Sasha'}, 'gender': 'female'}
    assert name_processor(raw_laureate) == {'name': 'Sasha'}


def test_create_processor_list():
    category_processor = create_processor(
        {'category': ['category', 'en']},
        list_processor=True,
    )
    raw_prizes = [
        {'category': {'en': 'Physics'}},
        {'category': {'en': 'Chemistry'}},
    ]
    assert category_processor(raw_prizes) == [
        {'category': 'Physics'},
        {'category': 'Chemistry'},
    ]

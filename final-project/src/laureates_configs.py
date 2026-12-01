"""Конфиги для обработки лауреатов"""

from src.json_dict_processing import create_processor
from src.prizes_configs import prize_processor


def process_year(year_string):
    """Получает год из даты"""
    year_part = year_string[:4]
    return int(year_part)


CONFIG_PERSON = {
    'id': (['id'], int),
    'name': ['knownName', 'en'],
    'gender': ['gender'],
    'birth_year': (['birth', 'date'], process_year),
    'country_birth': ['birth', 'place', 'country', 'en'],
    'country_now': ['birth', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor()),
}

CONFIG_ORG = {
    'id': (['id'], int),
    'name': ['orgName', 'en'],
    'founded_year': (['founded', 'date'], process_year),
    'country_founded': ['founded', 'place', 'country', 'en'],
    'country_now': ['founded', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor()),
}


def person_processor():
    return create_processor(CONFIG_PERSON)


def org_processor():
    return create_processor(CONFIG_ORG)


process_persons = person_processor()
process_orgs = org_processor()

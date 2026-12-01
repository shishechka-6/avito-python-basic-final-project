from src.laureates_configs import process_orgs, process_persons, process_year

RAW_CURIE = {
    'id': '6',
    'knownName': {'en': 'Marie Curie', 'se': 'Marie Curie'},
    'gender': 'female',
    'birth': {
        'date': '1867-11-07',
        'place': {
            'country': {'en': 'Russian Empire'},
            'countryNow': {'en': 'Poland'},
        },
    },
    'nobelPrizes': [
        {'awardYear': '1903', 'category': {'en': 'Physics'},
         'prizeStatus': 'received'},
        {'awardYear': '1911', 'category': {'en': 'Chemistry'},
         'prizeStatus': 'received'},
    ],
}

RAW_RED_CROSS = {
    'id': '482',
    'orgName': {'en': 'International Committee of the Red Cross'},
    'founded': {
        'date': '1863-00-00',
        'place': {
            'country': {'en': 'Switzerland'},
            'countryNow': {'en': 'Switzerland'},
        },
    },
    'nobelPrizes': [
        {'awardYear': '1917', 'category': {'en': 'Peace'},
         'prizeStatus': 'received'},
    ],
}


# process_year

def test_process_year_full_date():
    assert process_year('1867-11-07') == 1867


def test_process_year_zero_month_and_day():
    assert process_year('1863-00-00') == 1863


# process_persons

def test_process_persons_all_fields():
    flat_person = process_persons(RAW_CURIE)
    assert flat_person['id'] == 6
    assert flat_person['name'] == 'Marie Curie'
    assert flat_person['gender'] == 'female'
    assert flat_person['birth_year'] == 1867
    assert flat_person['country_birth'] == 'Russian Empire'
    assert flat_person['country_now'] == 'Poland'


def test_process_persons_prizes():
    curie_prizes = process_persons(RAW_CURIE)['prizes_relevant']
    assert len(curie_prizes) == 2
    assert curie_prizes[0]['category_en'] == 'Physics'
    assert curie_prizes[1]['award_year'] == 1911


def test_process_persons_without_birth_place():
    raw_person = {
        'id': '1',
        'knownName': {'en': 'Sasha'},
        'birth': {'date': '1990-05-20'},
    }
    flat_person = process_persons(raw_person)
    assert flat_person['birth_year'] == 1990
    assert flat_person['country_birth'] is None
    assert flat_person['country_now'] is None


# process_orgs

def test_process_orgs_all_fields():
    flat_org = process_orgs(RAW_RED_CROSS)
    assert flat_org['id'] == 482
    assert flat_org['name'] == 'International Committee of the Red Cross'
    assert flat_org['founded_year'] == 1863
    assert flat_org['country_founded'] == 'Switzerland'
    assert flat_org['country_now'] == 'Switzerland'


def test_process_orgs_without_founded():
    flat_org = process_orgs({'id': '1', 'orgName': {'en': 'Some Org'}})
    assert flat_org['founded_year'] is None
    assert flat_org['country_founded'] is None

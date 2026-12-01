from src.atribute_manager import add_attribute


def test_add_attribute():
    laureates = [
        {'name': 'Niels Bohr', 'birth_year': 1885, 'award_year': 1922},
        {'name': 'Marie Curie', 'birth_year': 1867, 'award_year': 1911},
    ]

    def get_age(record):
        return record['award_year'] - record['birth_year']

    add_attribute(laureates, 'age', get_age)
    assert laureates[0]['age'] == 37
    assert laureates[1]['age'] == 44
    # старые поля на месте
    assert laureates[0]['name'] == 'Niels Bohr'

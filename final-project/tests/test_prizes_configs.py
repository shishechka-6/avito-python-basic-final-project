from src.prizes_configs import prize_processor

RAW_PHYSICS_PRIZE = {
    'awardYear': '1903',
    'category': {'en': 'Physics', 'se': 'Fysik'},
    'prizeAmount': 141358,
    'prizeAmountAdjusted': 9857642,
    'prizeStatus': 'received',
    'motivation': {'en': 'in recognition of the extraordinary services'},
}


def test_prize_processor_one_prize():
    prizes_tool = prize_processor()
    processed = prizes_tool([RAW_PHYSICS_PRIZE])
    assert processed == [{
        'prize_amount': 141358,
        'prize_amount_adjusted': 9857642,
        'award_year': 1903,
        'category_en': 'Physics',
        'prize_status': 'received',
    }]


def test_prize_processor_missing_fields():
    prizes_tool = prize_processor()
    processed = prizes_tool([{}])
    assert processed == [{
        'prize_amount': None,
        'prize_amount_adjusted': None,
        'award_year': None,
        'category_en': None,
        'prize_status': None,
    }]

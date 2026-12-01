def filter_records(records, field, value):
    """Оставляет записи, где field равно value"""
    after_filter = []
    for record in records:
        if record[field] == value:
            after_filter.append(record)
    return after_filter


def group_by(records, fields):
    """Группирует записи по значениям полей"""
    groups = {}
    for record in records:
        keys = []
        for field in fields:
            keys.append(record[field])
        key = tuple(keys)
        if key not in groups:
            groups[key] = []
        groups[key].append(record)
    return groups


def aggregation(groups, metric_function, field):
    """Считает метрику в каждой группе"""
    result = {}
    for key, group_records in groups.items():
        result[key] = metric_function(group_records, field)
    return result


def amount_missing(records):
    """Считает, сколько пропусков в каждом поле"""
    missing = {}
    for field in records[0]:
        missing[field] = 0
    for record in records:
        for field in record:
            if record[field] is None:
                missing[field] += 1
    return missing

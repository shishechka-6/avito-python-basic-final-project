import statistics


def mean_value(records, field):
    """Среднее значение поля без учета пропусков"""
    mean_values = []
    for record in records:
        if record[field] is not None:
            mean_values.append(record[field])
    return statistics.mean(mean_values)


def median_value(records, field):
    """Медиана без учета пропусков"""
    median_values = []
    for record in records:
        if record[field] is not None:
            median_values.append(record[field])
    return statistics.median(median_values)


def max_value(records, field):
    """Максимум без учета пропусков"""
    max_values = []
    for record in records:
        if record[field] is not None:
            max_values.append(record[field])
    return max(max_values)


def count_records(records, field):
    """Кол-во записей с заполненным полем"""
    filled_values = []
    for record in records:
        if record[field] is not None:
            filled_values.append(record[field])
    return len(filled_values)


def tops(records, field, n):
    """Top-n записей по значению поля"""
    tops = []
    for record in records:
        if record[field] is not None:
            tops.append(record)

    def get_field(record):
        return record[field]

    sorted_tops = sorted(tops, key=get_field, reverse=True)
    return sorted_tops[:n]

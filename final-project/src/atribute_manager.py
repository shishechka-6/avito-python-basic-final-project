def add_attribute(records, new_field, get_value):
    """Добавляет в каждую запись новое поле"""
    for record in records:
        record[new_field] = get_value(record)

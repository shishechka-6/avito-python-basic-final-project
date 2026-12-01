"""Функции для обработки вложенных словарей по конфигу"""


def extract_nested_value(obj, keys):
    """Получает значение по пути keys"""
    current = obj
    for key in keys:
        current = current.get(key)
        if current is None:
            return None
    return current


def process_dictionary_with_config(dictionary, config):
    """Создает плоский словарь"""
    flat_dict = {}
    for attribute, attribute_rule in config.items():
        if isinstance(attribute_rule, tuple):
            path_list, process_function = attribute_rule
        else:
            path_list = attribute_rule
            process_function = None

        extracted_value = extract_nested_value(dictionary, path_list)

        if process_function is not None and extracted_value is not None:
            extracted_value = process_function(extracted_value)

        flat_dict[attribute] = extracted_value
    return flat_dict


def process_list_of_dicts_with_config(list_of_dicts, config):
    """Обрабатывает по конфигу каждый словарь"""
    processed_list = []
    for single_dict in list_of_dicts:
        flat_dict = process_dictionary_with_config(single_dict, config)
        processed_list.append(flat_dict)
    return processed_list


def create_processor(config, list_processor=False):
    """Возвращает функцию-обработчик с уже заданным конфигом"""
    def processor(data):
        if list_processor:
            return process_list_of_dicts_with_config(data, config)
        return process_dictionary_with_config(data, config)

    return processor

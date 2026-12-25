"""Инверсия словаря: В Python написать функцию с использованием dict 
comprehension, которая меняет местами ключи и значения (учесть 
возможные дубликаты значений)"""
def invert_dict(d: dict) -> dict:
    """Функция, которая меняет местами ключи и значения словаря."""
    # Собираем все уникальные значения
    unique_values = set(d.values())

    # Через dict comprehension: для каждого значения собираем список ключей
    inverted = {value: [k for k, v in d.items() if v == value] for value in unique_values}

    return inverted

data = {"a": 1, "b": 2, "c": 1, "d": 3}
print(invert_dict(data))

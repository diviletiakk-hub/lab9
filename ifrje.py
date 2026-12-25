"""Создать «Инвентарь». Использовать словарь (Python) 
для хранения товаров и их количества. Реализовать функции 
добавления, удаления и обновления количества"""
inventory = {
    "аптечка салева": 2,
    "тушёнка говядина(большая)": 4,
    "патрон 9мм (класса 3)": 120
}

def add_item(item, quantity):
    inventory[item] = inventory.get(item, 0) + quantity

def remove_item(item):
    if item in inventory:
        del inventory[item]

def update_quantity(item, quantity):
    if item in inventory:
        inventory[item] = quantity

add_item("аптечка салева", 2)
add_item("тушёнка говядина(большая)", 10)
update_quantity("патрон 9мм (класса 3)", 150)
remove_item("аптечка салева")

print("Текущий инвентарь: ", inventory)
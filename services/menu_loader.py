import json
from config import BASE_PATH

_menu_data = None

def load_menu():
    """Загружает структуру меню из JSON"""
    global _menu_data
    if _menu_data is None:
        with open(f'{BASE_PATH}/static/menu.json', 'r', encoding='utf-8') as f:
            _menu_data = json.load(f)
    return _menu_data

def get_button_by_key(buttons: list, key: str):
    """Рекурсивно ищет кнопку по ключу"""
    for button in buttons:
        if button.get("key") == key:
            return button
        if button.get("has_inner") and "inner_kb" in button:
            found = get_button_by_key(button["inner_kb"], key)
            if found:
                return found
    return None

def get_menu_structure():
    """Возвращает структуру меню"""
    return load_menu().get("events", [])
import re

def validate_url(url: str) -> bool:
    """Проверяет, является ли строка валидным URL"""
    url_pattern = re.compile(
        r'^https?://'  # http:// или https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # домен...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...или IP
        r'(?::\d+)?'  # опциональный порт
        r'(?:/?|[/?]\S+)$', re.IGNORECASE
    )
    return url_pattern.match(url) is not None

def validate_auditorium_input(text: str) -> bool:
    """Проверяет, похож ли ввод на номер аудитории"""
    # Должен содержать хотя бы одну букву и одну цифру
    has_letter = any(c.isalpha() for c in text)
    has_digit = any(c.isdigit() for c in text)
    return has_letter and has_digit and len(text) >= 2 and len(text) <= 10
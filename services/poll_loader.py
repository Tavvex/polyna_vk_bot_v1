import json
from config import BASE_PATH

_poll_url = None

def get_poll_url():
    """Загружает URL опроса из JSON"""
    global _poll_url
    if _poll_url is None:
        try:
            with open(f'{BASE_PATH}/static/poll.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
                _poll_url = data.get('url', 'https://forms.yandex.ru/')
        except (FileNotFoundError, json.JSONDecodeError):
            _poll_url = 'https://forms.yandex.ru/'
    return _poll_url
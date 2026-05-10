import json
from config import BASE_PATH

_auditoriums = None

def load_auditoriums():
    """Загружает справочник аудиторий из JSON"""
    global _auditoriums
    if _auditoriums is None:
        with open(f'{BASE_PATH}/data/auditoriums.json', 'r', encoding='utf-8') as f:
            _auditoriums = json.load(f)
    return _auditoriums

def normalize_input(text: str) -> str:
    """Нормализует ввод пользователя для поиска аудитории"""
    normalized = text.strip().lower().replace(" ", "")
    
    # Замена кириллицы на латиницу
    replacements = {
        'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd',
        'е': 'e', 'ё': 'e', 'ж': 'zh', 'з': 'z', 'и': 'i',
        'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n',
        'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't',
        'у': 'u', 'ф': 'f', 'х': 'h', 'ц': 'ts', 'ч': 'ch',
        'ш': 'sh', 'щ': 'sch', 'ъ': '', 'ы': 'y', 'ь': '',
        'э': 'e', 'ю': 'yu', 'я': 'ya'
    }
    
    for cyr, lat in replacements.items():
        normalized = normalized.replace(cyr, lat)
    
    return normalized

def find_auditorium(user_input: str):
    """Ищет аудиторию по вводу пользователя"""
    auditoriums = load_auditoriums()
    normalized_input = normalize_input(user_input)
    
    for item in auditoriums:
        # Проверяем точное совпадение с ID
        if item['id'].lower() == normalized_input:
            return {"id": item['id'], "name": item.get('name', '-')}
        
        # Проверяем варианты
        for variant in item.get('variants', []):
            if variant.lower() == normalized_input:
                return {"id": item['id'], "name": item.get('name', '-')}
    
    return None
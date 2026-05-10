import os
import uuid
from config import BASE_PATH

def save_photo(photo_bytes: bytes, filename: str = None) -> str:
    """Сохраняет изображение и возвращает путь к файлу"""
    media_dir = f'{BASE_PATH}/static/buttons_photos'
    os.makedirs(media_dir, exist_ok=True)
    
    if not filename:
        filename = f"{uuid.uuid4()}.jpg"
    
    file_path = os.path.join(media_dir, filename)
    
    with open(file_path, 'wb') as f:
        f.write(photo_bytes)
    
    return f"buttons_photos/{filename}"

def delete_photo(photo_path: str):
    """Удаляет изображение"""
    if photo_path:
        full_path = f"{BASE_PATH}/static/{photo_path}"
        if os.path.exists(full_path):
            os.remove(full_path)

def ensure_dir(path: str):
    """Создаёт директорию, если её нет"""
    os.makedirs(path, exist_ok=True)
from database.db import log_button_click as db_log_button_click

async def log_button_click(user_id: int, button_name: str):
    """Логирует нажатие на кнопку (обёртка для БД)"""
    db_log_button_click(user_id, button_name)
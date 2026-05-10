from vkbottle.bot import Message
from database.db import log_file_download, log_url_click
from utils.keyboards import create_main_dod_keyboard
from config import BASE_PATH
import os

async def handle_program_dod(message: Message):
    """Отправка PDF-файла программы ДОД"""
    user_id = message.from_id
    log_file_download(user_id)
    
    pdf_path = f"{BASE_PATH}/static/program_dod.pdf"
    
    if os.path.exists(pdf_path):
        await message.answer(
            "📄 Программа Дня открытых дверей\n\nФайл загружается..."
        )
        await message.answer(
            "Скачать программу можно по ссылке:\n"
            "https://mospolytech.ru/program_dod.pdf"
        )
    else:
        await message.answer(
            "❌ Файл программы временно недоступен.\n"
            "Пожалуйста, обратитесь к организаторам."
        )

async def handle_library(message: Message):
    """Отправка ссылки на Библиотеку карт"""
    user_id = message.from_id
    log_url_click(user_id)
    
    await message.answer(
        "🗺 Библиотека карт\n\n"
        "Перейдите по ссылке для просмотра карт корпусов:\n"
        "https://mospolynavigation.github.io/dod/\n\n"
        "Там вы найдёте:\n"
        "• Схемы этажей\n"
        "• Расположение аудиторий\n"
        "• Маршруты между корпусами"
    )

async def handle_site_route(message: Message):
    """Отправка ссылки на сайт с маршрутами"""
    user_id = message.from_id
    log_url_click(user_id)
    
    await message.answer(
        "✨ Построение маршрута на сайте\n\n"
        "Перейдите по ссылке:\n"
        "https://mpunav.ru/\n\n"
        "На сайте можно:\n"
        "• Построить маршрут между аудиториями\n"
        "• Увидеть время в пути\n"
        "• Получить текстовую инструкцию"
    )

async def handle_back_to_main(message: Message):
    """Возврат в главное меню"""
    await message.answer(
        "🏠 Вы вернулись в главное меню:",
        keyboard=create_main_dod_keyboard()
    )
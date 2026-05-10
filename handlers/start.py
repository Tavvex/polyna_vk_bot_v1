from vkbottle.bot import Message
from database.db import log_user_start
from utils.keyboards import create_main_dod_keyboard

async def start_handler(message: Message):
    """Обработчик команды /start"""
    user_id = message.from_id
    log_user_start(user_id)
    
    welcome_text = (
        "🕊 Полина - верный спутник для гостей Московского политеха!\n\n"
        "Я помогу вам сориентироваться в День открытых дверей:\n"
        "• Построить маршрут до аудитории\n"
        "• Найти нужное мероприятие\n"
        "• Посмотреть программу ДОД\n"
        "• И многое другое!\n\n"
        "Выберите действие на клавиатуре ниже 👇"
    )
    
    await message.answer(
        welcome_text,
        keyboard=create_main_dod_keyboard()
    )
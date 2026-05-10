import asyncio
from vkbottle.bot import Bot
from vkbottle import Keyboard, KeyboardButtonColor, Text

from config import VK_TOKEN, VK_GROUP_ID
from handlers.start import start_handler
from handlers.dod_menu import (
    handle_program_dod, handle_library, handle_site_route, handle_back_to_main
)
from handlers.route_builder import start_route_builder, route_input_handler, user_states
from handlers.events_navigation import show_events_menu, handle_menu_choice
from handlers.projects import show_projects, handle_project_choice
from handlers.stats import log_button_click
from utils.keyboards import create_main_dod_keyboard

bot = Bot(token=VK_TOKEN)

# ========== ОСНОВНЫЕ КОМАНДЫ ==========

@bot.on.message(text="/start")
async def start(message):
    await start_handler(message)

@bot.on.message(text="Навигация для Дня открытых дверей 🗓")
async def events(message):
    await log_button_click(message.from_id, "events_menu")
    await show_events_menu(message)

@bot.on.message(text="Построить маршрут на сайте ✨")
async def site_route(message):
    await log_button_click(message.from_id, "site_route")
    await handle_site_route(message)

@bot.on.message(text="Программа ДОД 📄")
async def program(message):
    await log_button_click(message.from_id, "program_dod")
    await handle_program_dod(message)

@bot.on.message(text="Библиотека карт 🗺")
async def library(message):
    await log_button_click(message.from_id, "library")
    await handle_library(message)

@bot.on.message(text="Выставка проектов 👀")
async def projects(message):
    await log_button_click(message.from_id, "projects")
    await show_projects(message)

@bot.on.message(text="Опрос ♥️")
async def poll(message):
    await log_button_click(message.from_id, "poll")
    from services.poll_loader import get_poll_url
    url = get_poll_url()
    await message.answer(
        f"Чего не хватает в боте? 🤔\n\n"
        f"Пройти опрос можно по ссылке:\n{url}",
        parse_mode="HTML"
    )

@bot.on.message(text="Построить новый маршрут 📌")
async def build_route(message):
    await start_route_builder(message)

@bot.on.message(text="Назад")
async def back(message):
    await handle_back_to_main(message)

@bot.on.message(text="🏠 Главное меню")
async def main_menu(message):
    await message.answer(
        "🏠 Вы вернулись в главное меню:",
        keyboard=create_main_dod_keyboard()
    )

# ========== ОБЩИЙ ОБРАБОТЧИК ДЛЯ ВСЕХ СООБЩЕНИЙ ==========

@bot.on.message()
async def handle_all_messages(message):
    text = message.text.strip()
    
    # Обработка проектов
    if text.startswith("📁 ") or text in ["◀️ Предыдущая", "Следующая ➡️"]:
        await handle_project_choice(message)
    # Обработка построения маршрута
    elif message.from_id in user_states:
        await route_input_handler(message)
    # Обработка навигации по меню
    elif not text.startswith("/") and text not in ["🏠 Главное меню", "◀️ Назад"]:
        await handle_menu_choice(message)

if __name__ == "__main__":
    print("🚀 Бот для Дня открытых дверей запущен!")
    print(f"Group ID: {VK_GROUP_ID}")
    bot.run_forever()
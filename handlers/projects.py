import json
import os
import re
from vkbottle.bot import Message
from vkbottle import Keyboard, KeyboardButtonColor, Text
from config import BASE_PATH
from database.db import log_button_click

# Хранилище текущей страницы для каждого пользователя
user_project_page = {}

def load_projects():
    """Загружает список проектов из JSON"""
    projects_path = f"{BASE_PATH}/static/projects.json"
    if os.path.exists(projects_path):
        with open(projects_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def build_projects_keyboard(projects: list, page: int, total_pages: int):
    """Создаёт ReplyKeyboard для проектов"""
    keyboard = Keyboard(one_time=False, inline=False)
    
    # Добавляем кнопки проектов на текущей странице
    for project in projects:
        keyboard.add(Text(f"📁 {project['name']}"), color=KeyboardButtonColor.PRIMARY)
        keyboard.row()
    
    # Кнопки навигации по страницам
    if page > 1:
        keyboard.add(Text("◀️ Предыдущая"), color=KeyboardButtonColor.SECONDARY)
        keyboard.row()
    if page < total_pages:
        keyboard.add(Text("Следующая ➡️"), color=KeyboardButtonColor.SECONDARY)
        keyboard.row()
    
    # Кнопка возврата в главное меню
    keyboard.add(Text("🏠 Главное меню"), color=KeyboardButtonColor.SECONDARY)
    
    return keyboard

async def show_projects(message: Message, page: int = 1):
    """Показывает страницу с проектами"""
    user_id = message.from_id
    projects = load_projects()
    
    if not projects:
        await message.answer("📁 Проектов пока нет.")
        return
    
    # Сохраняем текущую страницу для пользователя
    user_project_page[user_id] = page
    
    # Пагинация
    page_size = 3
    total_pages = (len(projects) + page_size - 1) // page_size
    page = max(1, min(page, total_pages))
    
    start_idx = (page - 1) * page_size
    end_idx = start_idx + page_size
    page_projects = projects[start_idx:end_idx]
    
    # Формируем текст
    projects_text = "👀 Выставка проектов\n\n"
    projects_text += "Предлагаю ознакомиться со студенческими проектами, "
    projects_text += "которые Вы можете подробнее рассмотреть на "
    projects_text += "Выставке проектов в А112а:\n\n"
    
    for i, project in enumerate(page_projects, 1):
        projects_text += f"{start_idx + i}. {project['name']}\n"
        projects_text += f"   📍 {project.get('location', 'А112а')}\n\n"
    
    projects_text += f"📄 Страница {page} из {total_pages}"
    
    # Создаём клавиатуру
    keyboard = build_projects_keyboard(page_projects, page, total_pages)
    
    await message.answer(projects_text, keyboard=keyboard)

async def handle_project_choice(message: Message):
    """Обрабатывает выбор проекта"""
    user_id = message.from_id
    text = message.text.strip()
    
    # Обработка служебных кнопок
    if text == "🏠 Главное меню":
        from utils.keyboards import create_main_dod_keyboard
        user_project_page.pop(user_id, None)
        await message.answer(
            "🏠 Вы вернулись в главное меню:",
            keyboard=create_main_dod_keyboard()
        )
        return
    
    if text == "◀️ Предыдущая":
        current_page = user_project_page.get(user_id, 1)
        await show_projects(message, current_page - 1)
        return
    
    if text == "Следующая ➡️":
        current_page = user_project_page.get(user_id, 1)
        await show_projects(message, current_page + 1)
        return
    
    # Обработка выбора проекта
    if text.startswith("📁 "):
        # Убираем префикс "📁 " (эмодзи + пробел)
        project_name = text.replace("📁 ", "", 1).strip()
        
        projects = load_projects()
        
        # Ищем проект по точному совпадению названия
        project = None
        for p in projects:
            if p['name'] == project_name:
                project = p
                break
        
        if project:
            # Логируем просмотр проекта
            log_button_click(user_id, f"project_{project.get('key', project_name)}")
            
            # Формируем сообщение с информацией о проекте
            message_text = f"📁 {project['name']}\n\n"
            message_text += project.get('description', 'Описание отсутствует')
            message_text += f"\n\n📍 Где найти: {project.get('location', 'А112а')}"
            
            await message.answer(message_text)
        else:
            await message.answer(f"❌ Проект «{project_name}» не найден.")
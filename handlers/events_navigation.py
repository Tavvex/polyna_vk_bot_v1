import json
from vkbottle.bot import Message
from vkbottle import Keyboard, KeyboardButtonColor, Text
from services.menu_loader import load_menu, get_button_by_key

# Хранилище для навигации по меню
user_navigation = {}

def build_reply_keyboard(buttons: list, parent_key: str = None):
    """Создаёт ReplyKeyboard (текстовые кнопки внизу экрана)"""
    keyboard = Keyboard(one_time=False, inline=False)
    
    for button in buttons:
        button_text = button.get("header", "Без названия")
        # Добавляем префикс для вложенных меню
        if parent_key:
            display_text = f"📁 {button_text}"
        else:
            display_text = button_text
        keyboard.add(Text(display_text), color=KeyboardButtonColor.PRIMARY)
        keyboard.row()
    
    # Добавляем служебные кнопки
    if parent_key:
        keyboard.add(Text("◀️ Назад"), color=KeyboardButtonColor.SECONDARY)
        keyboard.row()
    
    keyboard.add(Text("🏠 Главное меню"), color=KeyboardButtonColor.SECONDARY)
    
    return keyboard

async def show_events_menu(message: Message, parent_key: str = None):
    """Показывает меню мероприятий с помощью ReplyKeyboard"""
    user_id = message.from_id
    menu_data = load_menu()
    events = menu_data.get("events", [])
    
    # Определяем какие кнопки показывать
    if parent_key:
        current_button = get_button_by_key(events, parent_key)
        if current_button and current_button.get("has_inner"):
            buttons = current_button.get("inner_kb", [])
            header_text = current_button.get("message", "Выберите пункт:")
        else:
            buttons = events
            header_text = "🗓 Навигация для Дня открытых дверей\n\nВыберите интересующее вас мероприятие:"
    else:
        buttons = events
        header_text = "🗓 Навигация для Дня открытых дверей\n\nВыберите интересующее вас мероприятие:"
    
    # Сохраняем состояние навигации
    user_navigation[user_id] = {"path": parent_key}
    
    # Создаём клавиатуру
    keyboard = build_reply_keyboard(buttons, parent_key)
    
    await message.answer(header_text, keyboard=keyboard)

async def handle_menu_choice(message: Message):
    """Обрабатывает выбор пункта меню (для текстовых кнопок)"""
    user_id = message.from_id
    text = message.text.strip()
    
    # Обработка служебных кнопок
    if text == "🏠 Главное меню":
        from utils.keyboards import create_main_dod_keyboard
        user_navigation.pop(user_id, None)
        await message.answer(
            "🏠 Вы вернулись в главное меню:",
            keyboard=create_main_dod_keyboard()
        )
        return
    
    if text == "◀️ Назад":
        # Возврат на уровень выше
        nav_data = user_navigation.get(user_id, {})
        current_path = nav_data.get("path")
        
        # Находим родительский путь
        menu_data = load_menu()
        events = menu_data.get("events", [])
        parent_path = None
        
        if current_path:
            for ev in events:
                if ev.get("key") == current_path:
                    parent_path = None
                    break
                if ev.get("has_inner"):
                    for inner in ev.get("inner_kb", []):
                        if inner.get("key") == current_path:
                            parent_path = ev.get("key")
                            break
        
        user_navigation[user_id] = {"path": parent_path}
        
        # Показываем предыдущее меню
        if parent_path:
            parent_button = get_button_by_key(events, parent_path)
            buttons = parent_button.get("inner_kb", [])
            header_text = parent_button.get("message", "Выберите пункт:")
        else:
            buttons = events
            header_text = "🗓 Навигация для Дня открытых дверей\n\nВыберите интересующее вас мероприятие:"
        
        keyboard = build_reply_keyboard(buttons, parent_path)
        await message.answer(header_text, keyboard=keyboard)
        return
    
    # Убираем префикс 📁 если есть
    if text.startswith("📁 "):
        text = text.replace("📁 ", "", 1).strip()
    
    # Ищем выбранную кнопку
    menu_data = load_menu()
    events = menu_data.get("events", [])
    nav_data = user_navigation.get(user_id, {})
    current_path = nav_data.get("path")
    
    # Определяем список кнопок для поиска
    if current_path:
        current_button = get_button_by_key(events, current_path)
        if current_button and current_button.get("has_inner"):
            buttons = current_button.get("inner_kb", [])
        else:
            buttons = events
    else:
        buttons = events
    
    # Ищем выбранную кнопку
    selected_button = None
    for btn in buttons:
        if btn.get("header") == text:
            selected_button = btn
            break
    
    if not selected_button:
        await message.answer("Пункт не найден. Попробуйте снова.")
        return
    
    if selected_button.get("has_inner"):
        # Переход во вложенное меню
        user_navigation[user_id] = {"path": selected_button.get("key")}
        
        inner_buttons = selected_button.get("inner_kb", [])
        header_text = selected_button.get("message", "Выберите пункт:")
        
        keyboard = build_reply_keyboard(inner_buttons, selected_button.get("key"))
        await message.answer(header_text, keyboard=keyboard)
    else:
        # Отображение информации о мероприятии
        message_text = selected_button.get("message", "Информация отсутствует")
        description = selected_button.get("description", "")
        
        full_text = f"📌 {selected_button.get('header', 'Мероприятие')}\n\n{message_text}"
        if description:
            full_text += f"\n\n{description}"
        
        await message.answer(full_text)
        
        # Показываем текущее меню снова
        await message.answer("Выберите другое мероприятие или нажмите «◀️ Назад»:")
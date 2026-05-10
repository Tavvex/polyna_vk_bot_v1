from vkbottle.bot import Message
from services.auditorium_finder import find_auditorium

# Хранилище состояний пользователей
user_states = {}

async def start_route_builder(message: Message):
    """Начало построения маршрута"""
    user_id = message.from_id
    user_states[user_id] = {"step": "waiting_start"}
    
    await message.answer(
        "🗺️ Построение маршрута до аудитории\n\n"
        "Введите точку отправления (откуда начинаете путь):\n\n"
        "Примеры ввода:\n"
        "• н-102, н102, Н102\n"
        "• а-100, а100, А100\n"
        "• Ав1407 (для аудиторий на Автозаводской)\n\n"
        "Или отправьте «Отмена», чтобы прекратить."
    )

async def route_input_handler(message: Message):
    """Обработка ввода для маршрута"""
    user_id = message.from_id
    text = message.text.strip()
    
    if user_id not in user_states:
        return
    
    if text.lower() == "отмена":
        user_states.pop(user_id, None)
        await message.answer("❌ Построение маршрута отменено.")
        return
    
    state = user_states[user_id]
    
    if state["step"] == "waiting_start":
        # Ищем аудиторию отправления
        found = find_auditorium(text)
        if found:
            user_states[user_id]["start"] = found
            user_states[user_id]["step"] = "waiting_dest"
            await message.answer(
                f"✅ Точка отправления: {found['name'] or found['id']}\n\n"
                f"Теперь введите точку назначения (куда хотите попасть):\n\n"
                f"Примеры ввода:\n"
                f"• н-102, н102, Н102\n"
                f"• а-100, а100, А100\n\n"
                f"Или отправьте «Отмена»:"
            )
        else:
            await message.answer(
                f"❌ Аудитория не найдена.\n\n"
                f"Попробуйте ещё раз или введите «Отмена»:\n\n"
                f"Примеры правильного ввода:\n"
                f"• н-102, н102, Н102\n"
                f"• а-100, а100, А100"
            )
    
    elif state["step"] == "waiting_dest":
        start = state.get("start")
        destination = find_auditorium(text)
        
        if destination:
            # Формируем ссылку на маршрут
            route_url = f"https://mpunav.ru/?from={start['id']}&to={destination['id']}"
            
            await message.answer(
                f"🗺️ Маршрут построен!\n\n"
                f"📍 Откуда: {start['name'] or start['id']}\n"
                f"🎯 Куда: {destination['name'] or destination['id']}\n\n"
                f"🔗 Перейдите по ссылке для просмотра маршрута:\n"
                f"{route_url}\n\n"
                f"Маршрут будет отображён на интерактивной карте."
            )
            user_states.pop(user_id, None)
        else:
            await message.answer(
                f"❌ Аудитория назначения не найдена.\n\n"
                f"Попробуйте ещё раз или введите «Отмена»:\n\n"
                f"Примеры правильного ввода:\n"
                f"• н-102, н102, Н102\n"
                f"• а-100, а100, А100"
            )
from vkbottle import Keyboard, KeyboardButtonColor, Text, Callback

def create_text_keyboard(buttons: list, one_time: bool = False):
    """Создаёт обычную клавиатуру с текстовыми кнопками"""
    keyboard = Keyboard(one_time=one_time, inline=False)
    for button in buttons:
        keyboard.add(Text(button), color=KeyboardButtonColor.PRIMARY)
        keyboard.row()
    return keyboard

def create_inline_keyboard(buttons: list, columns: int = 1):
    """Создаёт inline-клавиатуру с кнопками"""
    keyboard = Keyboard(inline=True)
    for i, button in enumerate(buttons):
        keyboard.add(
            Callback(button["text"], payload=button.get("payload", {})),
            color=KeyboardButtonColor.PRIMARY
        )
        if (i + 1) % columns == 0:
            keyboard.row()
    return keyboard

def create_main_dod_keyboard():
    """Создаёт главную клавиатуру для Дня открытых дверей"""
    keyboard = Keyboard(one_time=False, inline=False)
    
    buttons = [
        "Навигация для Дня открытых дверей 🗓",
        "Построить маршрут на сайте ✨",
        "Программа ДОД 📄",
        "Библиотека карт 🗺",
        "Выставка проектов 👀",
        "Опрос ♥️"
    ]
    
    for button in buttons:
        keyboard.add(Text(button), color=KeyboardButtonColor.PRIMARY)
        keyboard.row()
    
    return keyboard

def create_back_keyboard():
    """Создаёт клавиатуру с кнопкой 'Назад'"""
    keyboard = Keyboard(one_time=False, inline=False)
    keyboard.add(Text("Назад"), color=KeyboardButtonColor.SECONDARY)
    return keyboard
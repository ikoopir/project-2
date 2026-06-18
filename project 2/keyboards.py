# keyboards.py
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_main_keyboard() -> ReplyKeyboardMarkup:
    buttons = [
        [KeyboardButton(text="📚 Учить"), KeyboardButton(text="📊 Статистика")],
        [KeyboardButton(text="🏆 Рейтинг"), KeyboardButton(text="🎯 Тест")],
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
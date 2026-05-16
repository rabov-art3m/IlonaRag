from aiogram.utils.keyboard import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)


main = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Нужна помощь"),
            KeyboardButton(text="Техподдержка")
        ]
    ],
    resize_keyboard=True
)

rate_answer = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="4", callback_data="rating_4"),
            InlineKeyboardButton(text="3", callback_data="rating_3"),
            InlineKeyboardButton(text="2", callback_data="rating_2"),
            InlineKeyboardButton(text="1", callback_data="rating_1"),
        ],
        [
            InlineKeyboardButton(text="Пропустить", callback_data="rating_0")
        ]
    ]
)

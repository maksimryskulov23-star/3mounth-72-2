from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import  InlineKeyboardMarkup, InlineKeyboardButton

main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='/start'), KeyboardButton(text='/mem')],
        [KeyboardButton(text='/random'), KeyboardButton(text='/time')],  
    ],
    resize_keyboard=True
)

menu_inline = InlineKeyboardMarkup( 
    inline_keyboard=[
        [InlineKeyboardButton(text='Mem', callback_data='mem')]
    ]
)
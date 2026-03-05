from telebot import types
from texts import LANGUAGES

# 1. Tilni tanlash (Inline)
def lang_markup():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data='lang_uz'))
    markup.add(types.InlineKeyboardButton("🇷🇺 Русский", callback_data='lang_ru'))
    markup.add(types.InlineKeyboardButton("🇺🇸 English", callback_data='lang_en'))
    return markup

# 2. Asosiy menyu
def main_menu(lang):
    t = LANGUAGES[lang]
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(t['search'])
    markup.add(t['favs'], t['settings'])
    markup.add(t['about'])
    return markup

# 3. Sozlamalar menyusi
def settings_menu(lang):
    t = LANGUAGES[lang]
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    markup.add(t['admin'], t['change_lang'], t['back'])
    return markup
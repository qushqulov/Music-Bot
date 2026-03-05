import telebot
from config import TOKEN
from keyboards import lang_markup, main_menu, settings_menu
from texts import LANGUAGES

bot = telebot.TeleBot(TOKEN)

# Foydalanuvchi tilini vaqtincha saqlash (Keyinchalik DB ga o'tkazasiz)
user_langs = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🇺🇿 Tilni tanlang / 🇷🇺 Выберите язык / 🇺🇸 Select language:", reply_markup=lang_markup())

@bot.callback_query_handler(func=lambda call: call.data.startswith('lang_'))
def set_language(call):
    lang_code = call.data.split('_')[1] # 'uz', 'ru' yoki 'en'
    user_langs[call.message.chat.id] = lang_code
    
    msg = LANGUAGES[lang_code]['select_lang']
    bot.delete_message(call.message.chat.id, call.message.message_id)
    bot.send_message(call.message.chat.id, "✅ Done!", reply_markup=main_menu(lang_code))

@bot.message_handler(func=lambda message: True)
def handle_text(message):
    chat_id = message.chat.id
    lang = user_langs.get(chat_id, 'uz') # Default 'uz'
    t = LANGUAGES[lang]

    if message.text == t['settings']:
        bot.send_message(chat_id, t['settings'], reply_markup=settings_menu(lang))
    
    elif message.text == t['back']:
        bot.send_message(chat_id, "⬅️", reply_markup=main_menu(lang))
        
    elif message.text == t['change_lang']:
        bot.send_message(chat_id, t['select_lang'], reply_markup=lang_markup())
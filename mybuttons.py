from telebot import types

def get_lang():
    kb = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Русский язык🇷🇺", callback_data="Русский язык🇷🇺")
    btn2 = types.InlineKeyboardButton("O'zbek tili🇺🇿", callback_data="O'zbek tili🇺🇿")
    kb.row(btn1, btn2)
    return kb

# num_button
def num_button():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn = types.KeyboardButton(text="Отправить номер телефона📞", request_contact=True)
    kb.add(btn)
    return kb

def uz_num_button():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn = types.KeyboardButton(text="Telefon raqamini yuboring📞", request_contact=True)
    kb.add(btn)
    return kb

# loc_button
def loc_button():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn = types.KeyboardButton(text="Отправить локацию📍", request_location=True)
    kb.add(btn)
    return kb

def uz_loc_button():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn = types.KeyboardButton(text="Joylashuvni yuborish📍", request_location=True)
    kb.add(btn)
    return kb
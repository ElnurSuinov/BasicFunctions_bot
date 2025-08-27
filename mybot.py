import telebot
import mybuttons
import mydatabase

bot = telebot.TeleBot('TOKEN')

user_language = {}

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    user_name = message.text
    if user_id not in user_language:
        bot.send_message(user_id, 'Пожалуйста, выберите язык / Iltimos, tilni tanlang:',
                         reply_markup=mybuttons.get_lang())
    elif user_id in user_language:
        if mydatabase.check_user(user_id):
            if user_language[user_id] == 'ru':
                bot.send_message(user_id, f'Добро пожаловать, {user_name}!',
                             reply_markup=telebot.types.ReplyKeyboardRemove())
            elif user_language[user_id] == 'uz':
                bot.send_message(user_id, f'Xush kelibsiz, {user_name}!',
                             reply_markup=telebot.types.ReplyKeyboardRemove())
        else:
            if user_language[user_id] == 'ru':
                bot.send_message(user_id, 'Привет, как тебя зовут?',
                                 reply_markup=telebot.types.ReplyKeyboardRemove())
                bot.register_next_step_handler(message, get_name)
            elif user_language[user_id] == 'uz':
                bot.send_message(user_id, 'Salom, ismingiz nima?',
                                 reply_markup=telebot.types.ReplyKeyboardRemove())
                bot.register_next_step_handler(message, get_name)

def get_name(message):
    user_id = message.from_user.id
    user_name = message.text
    if user_language[user_id] == "ru":
        bot.send_message(user_id,
                         f'Приятно познакомиться, {user_name}!\nОтправьте свой номер телефона📞:',
                         reply_markup=mybuttons.num_button())
    elif user_language[user_id] == "uz":
        bot.send_message(user_id,
                         f'Tanishganimdan xursandman, {user_name}!\nTelefon raqamingizni yuboring📞:',
                         reply_markup=mybuttons.uz_num_button())
    bot.register_next_step_handler(message, get_num, user_name)

def get_num(message, user_name):
    user_id = message.from_user.id
    if message.contact:
        phone_number = message.contact.phone_number
        if user_language[user_id] == "ru":
            bot.send_message(user_id, 'Отправьте свою локацию📍:',
                             reply_markup=mybuttons.loc_button())
        elif user_language[user_id] == 'uz':
            bot.send_message(user_id, 'Joylashuvingizni yuboring📍:',
                             reply_markup=mybuttons.uz_loc_button())
        bot.register_next_step_handler(message, get_loc, user_name,phone_number)
    else:
        if user_language[user_id] == 'ru':
            bot.send_message(user_id, 'Пожалуйста, используйте кнопку для отправки номера')
        elif user_language[user_id] == 'uz':
            bot.send_message(user_id, 'Iltimos, telefon raqamini yuborish uchun tugmani ishlating')
        bot.register_next_step_handler(message, get_num, user_name)


def get_loc(message, user_name, phone_number):
    user_id = message.from_user.id
    if message.location:
        mydatabase.register(user_id, user_name, phone_number)
        if user_language[user_id] == 'ru':
            bot.send_message(user_id,
                             f'Регистрация прошла успешно!\n'
                             f'Имя: {user_name}\n'
                             f'Номер телефона: {phone_number}')
            bot.send_location(user_id,
                              latitude=message.location.latitude, longitude=message.location.longitude)
            bot.send_message(user_id,
                             'Теперь вы можете пользоваться ботом!',
                             reply_markup=telebot.types.ReplyKeyboardRemove())
        elif user_language[user_id] == 'uz':
            bot.send_message(user_id,
                             f'Roʻyxatdan oʻtish muvaffaqiyatli yakunlandi!\n'
                             f'Ism: {user_name}\n'
                             f'Telefon raqami: {phone_number}')
            bot.send_location(user_id,
                              latitude=message.location.latitude, longitude=message.location.longitude)
            bot.send_message(user_id, 'Endi botdan foydalanishingiz mumkin!',
                             reply_markup=telebot.types.ReplyKeyboardRemove())
    else:
        if user_language[user_id] == 'ru':
            bot.send_message(user_id, 'Пожалуйста, отправьте свою локацию через кнопку')
        elif user_language[user_id] == 'uz':
            bot.send_message(user_id, 'Iltimos, joylashuvingizni tugma orqali yuboring')
        bot.register_next_step_handler(message, get_loc, user_name, phone_number)

@bot.callback_query_handler(func = lambda call: True)
def choose_lang(call):
    user_id = call.from_user.id
    lang = call.data
    if lang == "Русский язык🇷🇺":
        user_language[user_id] = 'ru'
        bot.send_message(call.message.chat.id, "Вы выбрали русский язык!")
        bot.send_message(user_id, 'Отправьте /start для продолжения',
                         reply_markup=telebot.types.ReplyKeyboardRemove())
    elif lang == "O'zbek tili🇺🇿":
        user_language[user_id] = 'uz'
        bot.send_message(call.message.chat.id, "Siz o'zbek tilini tanladingiz!")
        bot.send_message(user_id, 'Davom etish uchun yuboring /start',
                         reply_markup=telebot.types.ReplyKeyboardRemove())
    bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    bot.answer_callback_query(call.id)

bot.polling(non_stop=True)
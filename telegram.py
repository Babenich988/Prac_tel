from gc import callbacks

import telebot
import webbrowser
from telebot import types# библиотека для кнопок
#Обращение по token
#bot = telebot.TeleBot("8338387483:AAGrx-fxcA_qc9pgbVgqBH-pWDcTNkIdry8")
# ПРИСВАИВАНИЕ ФУНКЦИИ ДЛЯ СЛОВА
@bot.message_handler(commands=['site'])#Декоратор для отслеживания функции(в [] можно прописать все команды через запятую для работы ['main', 'start'])
def site(message):# функция хранит информацию про пользователя и чат
    webbrowser.open('https://www.youtube.com/watch?v=-l_CYgBj4IE&list=PL0lO_mIqDDFUev1gp9yEwmwcy8SicqKbt&index=2')#загрузка сайта(можно вставить страничку для платформы покупок)


#Кнопки для ввода текста
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup()  # Создаю объект через replykeyboardmarkup
    btn1 = types.KeyboardButton("Перейти на сайт")
    btn2 = types.KeyboardButton("Удалить фото")
    btn3 = types.KeyboardButton("Изменить текст")
    markup.row(btn1)  # 1 кнопка в 1 ряду
    markup.row(btn2, btn3)  # 2 кнопки во 2 ряду
    file=open("./photo/eyes.png", "rb")# открытие фото(можно и видео формата mp4) с форматом открытия rb(чтение)
    bot.send_photo(message.chat.id, file, reply_markup=markup)#Отправляем изображение(если видео, то bot.send_video)
    #bot.send_message(message.chat.id, "Привет", reply_markup=markup)
    bot.register_next_step_handler(message, on_click)# срабатывание следующей функции всего 1 раз

#Функция для обработки следующего действия
def on_click(message):
    if message.text == 'Перейти на сайт':
        bot.send_message(message.chat.id, 'Website is open')
    elif message.text == 'Удалить фото':
        bot.send_message(message.chat.id, 'Delete')


@bot.message_handler(commands=['help'])# Декоратор для отслеживания функции(в [] можно прописать все команды через запятую для работы ['main', 'start'])
def main(message):# функция хранит информацию про пользователя и чат
    bot.send_message(message.chat.id, "<b>Информация о боте<b>!", parse_mode='html')#ID ЧАТА ДЛЯ ВЗАИМОДЕЙСТВИЯ, ТЕКСТ ПОСЛЕ НАЖАТИЯ и форматирование строки


@bot.message_handler(commands=['hello'])#Декоратор для отслеживания функции(в [] можно прописать все команды через запятую для работы ['main', 'start'])
def main(message):# функция хранит информацию про пользователя и чат
    bot.send_message(message.chat.id, f"Привет, {message.from_user.first_name}")#Id чата для взаимодействия и получение имени из чата через message


@bot.message_handler()#Декоратор для отслеживания функции ввода текста
def info(message):# функция хранит информацию про пользователя и чат
    if message.text.lower() == "привет":
        bot.send_message(message.chat.id,f"Привет, {message.from_user.first_name}")  # Id чата для взаимодействия и получение имени из чата через message
    elif message.text.lower() =="id":
        bot.reply_to(message, f"ID: {message.from_user.id}")


@bot.message_handler(content_types=['audio', 'photo', 'video'])#Декоратор для отслеживания входящих файлов с определенным разрешением
def get_photo(message):# функция хранит информацию про пользователя и чат
    # встроенные кнопки по порядку
    #markup=types.InlineKeyboardMarkup()# Создаю объект
    #markup.add(types.InlineKeyboardButton("Перейти на сайт", url="https://google.com"))# Создаю встроенную кнопку
    #markup.add(types.InlineKeyboardButton("Удалить фото", callback_data='delete'))  # Создаю встроенную кнопку, где callback_data-функция, которая будет отвечать за действие кнопки.
    #markup.add(types.InlineKeyboardButton("Изменить текст",callback_data='edit'))  # Создаю встроенную кнопку, где callback_data-функция, которая будет отвечать за действие кнопки.
    #bot.reply_to(message, "Какое красивое фото!", reply_markup=markup)# обработка фото и добавляю кнопку под фото
    # Расположение кнопок в другом порядке
    markup = types.InlineKeyboardMarkup()  # Создаю объект
    btn1 = types.InlineKeyboardButton("Перейти на сайт", url="https://google.com")
    btn2 = types.InlineKeyboardButton("Удалить фото", callback_data='delete')
    btn3 = types.InlineKeyboardButton("Изменить текст", callback_data='edit')
    markup.row(btn1)  # 1 кнопка в 1 ряду
    markup.row(btn2, btn3)#2 кнопки во 2 ряду
    bot.reply_to(message, "Какое красивое фото!", reply_markup=markup)


#Обработчик нажатия callback_data
@bot.callback_query_handler(func=lambda callback: True)# Декоратор
def callback_message(callback):# Принимаем параметр из декоратора
    if callback.data == "delete":# если название delete
        bot.delete_message(callback.message.chat.id, callback.message.message_id-1)# Удаляем предпоследнее сообщение по id чата и id сообщения
    elif callback.data == "edit":
        bot.edit_message_text('Edit text', callback.message.chat.id, callback.message.message_id)#Редактируем текст


bot.polling(none_stop=True)#Постоянное выполнение программы
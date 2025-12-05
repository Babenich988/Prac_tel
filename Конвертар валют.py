import telebot
from currency_converter import CurrencyConverter
from telebot import types

bot=telebot.TeleBot("8338387483:AAGrx-fxcA_qc9pgbVgqBH-pWDcTNkIdry8")
currency=CurrencyConverter()
amount=0

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет, введите сумму:")#Просим ввести сумму
    bot.register_next_step_handler(message, summa)#Следующее действие


def summa(message):#Получать данные и записывать их в переменную+ создадим кнопки для выбора валюты
    global amount
    try:# обработчик решений
        amount=int(message.text.strip())#Текст от пользователя
    except ValueError:# ошибка
        bot.send_message(message.chat.id, "Неверный формат. Впишите сумму:", reply_markup=markup)
        bot.register_next_step_handler(message, summa)  # Следующее действие
        return
    if amount > 0:
        markup = types.InlineKeyboardMarkup(row_width=2)#в 1 ряду максимум 2 кнопки
        btn1=types.InlineKeyboardButton('USD/EUR', callback_data='usd/eur')
        btn2=types.InlineKeyboardButton('EUR/USD', callback_data='eur/usd')
        btn3 = types.InlineKeyboardButton('USD/GBP', callback_data='usd/gbp')
        btn4 = types.InlineKeyboardButton('Другое значение', callback_data='else')
        markup.add(btn1, btn2, btn3, btn4)
        bot.send_message(message.chat.id, "Выбирите пару валют:", reply_markup=markup)
    else:
        bot.send_message(message.chat.id, "Число должно быть больше 0. Впишите сумму:", reply_markup=markup)
        bot.register_next_step_handler(message, summa)  # Следующее действие


@bot.callback_query_handler(func=lambda call: True)#Функция для обработки кнопок
def callback(call):
    if call.data != 'else':#Если передаваемое значение не равно else
        values=call.data.upper().split('/')#Текст для конвертации(callback_data)
        res=currency.convert(amount,values[0],values[1])#Перевод нашего числа(amount) из 1(values[0]) единицы во 2 (values[1]).
        bot.send_message(call.message.chat.id, f'Получается: {round(res, 2)}. Можете заново вписать сумму.')
        bot.register_next_step_handler(call.message, summa)
    else:
        bot.send_message(call.message.chat.id, 'Введите пару значений через слэщ')
        bot.register_next_step_handler(call.message, my_currency)


def my_currency(message):
    try:#Обработчик событий
        values = message.text.upper().split('/')  # Текст для конвертации, только берем из сообщения(callback_data)
        res = currency.convert(amount, values[0],values[1])  # Перевод нашего числа(amount) из 1(values[0]) единицы во 2 (values[1]).
        bot.send_message(message.message.chat.id, f'Получается: {round(res, 2)}. Можете заново вписать сумму.')
        bot.register_next_step_handler(message, summa)
    except Exception:#Если случается любая ошибка
        bot.send_message(message.message.chat.id, f'Что-то не так. Впишите значение заново')
        bot.register_next_step_handler(message, my_currency)#Чтобы снова вводить информацию

bot.polling(none_stop=True)
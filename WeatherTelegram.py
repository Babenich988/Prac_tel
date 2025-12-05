import telebot
import requests
import json# Корректная обработка json.
import os

bot=telebot.TeleBot("8338387483:AAGrx-fxcA_qc9pgbVgqBH-pWDcTNkIdry8")
API = '799510912ff882ac50a22b56ab6f9f6e'


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет. Рад тебя видеть. Введи название города.")


@bot.message_handler(content_types=['text'])
def get_weather(message):
    city = message.text.strip().lower()
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric')
    if res.status_code == 200:#Проверка на корректность имени города
        data = json.loads(res.text)#Загружаем файл
        temp = data['main']['temp']#температура
        bot.reply_to(message, f'Сейчас погода: {temp}°C')#Выводим инфу про температуру
        image = 'sunny.jpg' if temp > 5.0 else 'sunny-cloud.jpg'
        # Правильный путь к файлу
        file_path = os.path.join(r'D:\Папка Дениса\Denis\Python\photo', image)
        # Проверяем существование файла
        if os.path.exists(file_path):
            try:
                with open(file_path, 'rb') as file:
                    bot.send_photo(message.chat.id, file)
            except Exception as e:
                bot.reply_to(message, f'Ошибка при отправке фото: {e}')
        else:
            bot.reply_to(message, f'Файл не найден: {file_path}')
    else:
        bot.reply_to(message, 'Город указан неверно!')


bot.polling(none_stop=True)#Постоянное выполнение программы

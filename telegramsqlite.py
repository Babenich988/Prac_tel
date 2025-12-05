import telebot
import sqlite3

bot = telebot.TeleBot("8338387483:AAGrx-fxcA_qc9pgbVgqBH-pWDcTNkIdry8")
name = None

@bot.message_handler(commands=['start'])
def start(message):
    conn = sqlite3.connect("photo/telegram.db")
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            pass TEXT
        )
    ''')

    conn.commit()
    cur.close()
    conn.close()

    bot.send_message(message.chat.id, "Введите ваше имя для регистрации.")
    bot.register_next_step_handler(message, user_name)

def user_name(message):
    global name
    name = message.text.strip()
    bot.send_message(message.chat.id, "Введите пароль.")
    bot.register_next_step_handler(message, user_pass)

def user_pass(message):
    password = message.text.strip()

    conn = sqlite3.connect("photo/telegram.db")
    cur = conn.cursor()

    cur.execute("INSERT INTO users (name, pass) VALUES (?, ?)", (name, password))
    conn.commit()
    cur.close()
    conn.close()

    markup = telebot.types.InlineKeyboardMarkup()
    btn = telebot.types.InlineKeyboardButton("Список пользователей", callback_data='users')
    markup.add(btn)

    bot.send_message(message.chat.id, "Пользователь зарегистрирован!", reply_markup=markup)


#Список всех пользователей
@bot.callback_query_handler(func=lambda call: True)
def callback(call):# Подключаемся к БД и получаем все записи
    conn = sqlite3.connect("photo/telegram.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")# выбираем все поля из users
    users=cur.fetchall()#Вернет все найденные записи

    info=''#Переменная для вывода данных
    for el in users:
        info+=f'Имя: {el[1]}, пароль: {el[2]}\n'

    cur.close()
    conn.close()

    bot.send_message(call.message.chat.id, info)

bot.polling(none_stop=True)#Постоянное выполнение программы

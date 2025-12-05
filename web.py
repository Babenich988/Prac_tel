from aiogram import Bot, Dispatcher, executor, types
from aiogram.types.web_app_info import WebAppInfo
import json
bot=Bot("8338387483:AAGrx-fxcA_qc9pgbVgqBH-pWDcTNkIdry8")# Похожие создание бота создание бота
dp=Dispatcher(bot)# для работы с ботом

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Открыть веб страницу', web_app=WebAppInfo(url='https://babenich988.github.io/Prac_tel/')))
    await message.answer('Привет, мой друг', reply_markup=markup)

@dp.message_handler(content_types=['web_app_data'])
async def web_app(message: types.Message):
    res=json.loads(message.web_app_data.data)# конвертируем строку в json объект
    await message.answer(f'Name: {res["name"]}. Email: {res["email"]}. Phone: {res["email"]}')#Получаем данные из data


executor.start_polling(dp)# постоянная работа
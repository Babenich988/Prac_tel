from aiogram import Bot, Dispatcher, executor, types
from aiogram.types.web_app_info import WebAppInfo
bot=Bot("8338387483:AAGrx-fxcA_qc9pgbVgqBH-pWDcTNkIdry8")# Похожие создание бота создание бота
dp=Dispatcher(bot)# для работы с ботом

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    markup = types.ReplyKeyboardMarkup()
    markup.add(types.KeyboardButton('Открыть веб страницу', web_app=WebAppInfo(url='https://itproger.com')))
    await message.answer('Привет, мой друг', reply_markup=markup)

executor.start_polling(dp)# постоянная работа
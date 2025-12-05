import aiogram

bot=Bot("8338387483:AAGrx-fxcA_qc9pgbVgqBH-pWDcTNkIdry8")# Похожие создание бота создание бота
dp=Dispatcher(bot)# для работы с ботом

@dp.message_handler(content_types=['photo'])# отслеживание команд или content_types=["text, video, photo"]
async def start(message: types.Message):# асинхронная функция
    #await message.answer('Hello')# тот же самый send_message, но без chat.id
    await message.reply('Hello')# ответ, как reply_to
    #file=open('photo/sunny.jpg', 'rb')
    #await message.answer_photo(file)# отправить определенный файл пользователю


@dp.message_handler(commands=['inline'])
async def info(message: types.Message):
    markup = types.InlineKeyboardMarkup(row_width=2)# создание встроенных кнопок
    markup.add(types.InlineKeyboardButton('Site', url='https://google.com'))
    markup.add(types.InlineKeyboardButton('Hello', callback_data='hello'))# ВЫПОЛНЯЕТСЯ ДЕЙСТВИЕ
    await message.reply('Hello', reply_markup=markup)

@dp.callback_query_handler()
async def callback(call):
    await call.message.answer(call.data)


@dp.message_handler(commands=['reply'])
async def reply(message: types.Message):
    markup = types.ReplyKeyboardMarkup(row_width=2, one_time_keyboard=True)#one_time_keyboard=True-покажется 1 раз.
    markup.add(types.ReplyKeyboardButton('Site'))
    markup.add(types.ReplyKeyboardButton('Website'))  # ВЫПОЛНЯЕТСЯ ДЕЙСТВИЕ
    await message.answer('Hello', reply_markup=markup)
executor.start_polling(dp)# постоянная работа

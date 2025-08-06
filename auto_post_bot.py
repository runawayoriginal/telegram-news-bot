from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

# 🔑 Токен и ID канала
TOKEN = "7963178434:AAE1-1lEoNP6daBLGU6jN0MuOGSXesz3-ro"
CHANNEL_ID = -1002776999453  # @gosnomer045

# 📩 Обработка сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    caption = f"📢 Сообщение от @{user.username or user.first_name}"

    # Фото с подписью
    if update.message.photo:
        largest_photo = update.message.photo[-1]
        await context.bot.send_photo(
            chat_id=CHANNEL_ID,
            photo=largest_photo.file_id,
            caption=f"{caption}\n{update.message.caption or ''}"
        )
    # Текст
    elif update.message.text:
        await context.bot.send_message(
            chat_id=CHANNEL_ID,
            text=f"{caption}\n{update.message.text}"
        )

# 🚀 Запуск бота
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_message))
app.run_polling()
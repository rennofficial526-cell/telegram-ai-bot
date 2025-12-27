from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import os

async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ဟယ်လို 😊\Bot အသက်ဝင်လာပါပြီ!"
    )

app = ApplicationBuilder().token(os.getenv(" 8574568637:AAGKyI0qNmafeoxS_l0F0p-I3q3HT5roUcY ")).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hello))
app.run_polling()

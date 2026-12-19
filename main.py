import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 TURKI AI TRADING\n\n"
        "أهلاً بك في البوت!\n"
        "اختر الأمر:\n"
        "/pairs - اختيار الزوج\n"
        "/signal - طلب إشارة تجريبية"
    )

async def pairs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "اختر زوج التداول:\n"
        "EUR/USD\n"
        "GBP/USD\n"
        "USD/JPY"
    )

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⏳ جاري تجهيز نظام تحليل الأسعار.\n"
        "لن يتم إصدار إشارة قبل توفر بيانات حقيقية."
    )

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN غير موجود")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("pairs", pairs))
    app.add_handler(CommandHandler("signal", signal))

    app.run_polling()

if __name__ == "__main__":
    main()

# turki-ai-tradingimport os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🔥 أهلاً بك في TURKI AI TRADING\n\n"
        "البوت جاهز لاستقبال صور الشارت للتحليل.\n"
        "أرسل صورة الشارت للبدء."
    )

@bot.message_handler(content_types=['photo'])
def photo(message):
    bot.reply_to(message, "📊 وصلت صورة الشارت. التحليل الذكي سيتم إضافته في الخطوة التالية.")

bot.infinity_polling()

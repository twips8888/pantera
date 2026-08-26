from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ===== НАСТРОЙКИ =====
BOT_TOKEN = "8580541821:AAGrGrnjGcv83AAtjFJltyNicYPal_WbL_U"
CHANNEL_LINK = "https://t.me/+70RDGLt4zwI1ZTgy"
# ====================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 Привет! Видео тут.\n\n"
        "🔥 Чтобы посмотреть, перейди в закрытый канал:\n"
        f"{CHANNEL_LINK}\n\n"
        "⚠️ После перехода нажми «Вступить» — и видео будет доступно."
    )
    await update.message.reply_text(text)

if __name__ == '__main__':
    print("🤖 Бот запускается...")
    
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    
    print("✅ Бот работает! Напишите /start в Telegram.")
    app.run_polling()
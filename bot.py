import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TELEGRAM_TOKEN = "7901107246:AAHQT8xiYewpirQiaD-IOc-A63_u8Xm1Zdk"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    response = f"🤖 سلام! من ربات حسن هستم!\n\nپیام تو: '{user_message}'\n\n✅ این اولین ربات هوش مصنوعی توئه! 🚀"
    await update.message.reply_text(response)

def main():
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("✅ ربات فعال شد! برو به: t.me/hasan_ai_1111_bot")
    application.run_polling()

if __name__ == '__main__':
    main()

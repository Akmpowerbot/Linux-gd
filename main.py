from flask import Flask
from telegram import Update, InputFile
from telegram.ext import Application, CommandHandler, ContextTypes
import os
import threading

app = Flask(__name__)

TOKEN = os.getenv("BOT_TOKEN")

# /start command with poster
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bot = context.bot
    bot_id = (await bot.get_me()).id
    chat = update.effective_chat

    admins = await bot.get_chat_administrators(chat.id)
    admin_ids = [admin.user.id for admin in admins]

    poster_path = "poster.png"

    if bot_id in admin_ids:
        if os.path.exists(poster_path):
            await update.message.reply_photo(
                photo=InputFile(poster_path),
                caption="✅ Bot is running!\nI will auto-approve join requests."
            )
        else:
            await update.message.reply_text(
                "✅ Bot is running!\nI will auto-approve join requests."
            )
    else:
        await update.message.reply_text(
            "⚠️ Please make me *Admin* with Add Users permission."
        )

# Flask route (for Render health check)
@app.route('/')
def home():
    return "Bot is alive!"

def run_bot():
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.run_polling()

if __name__ == '__main__':
    # Bot ko background thread me run karna
    threading.Thread(target=run_bot).start()
    # Flask app run karna (Render ke liye)
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

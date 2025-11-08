import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        chat_name = update.message.chat.title
        await update.message.reply_text(
            f"👋 Benvenuto/a {member.first_name} nel gruppo *{chat_name}*! 🎉\\n"
            f"Leggi le regole e sentiti libero/a di presentarti 😊",
            parse_mode="Markdown"
        )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))

if __name__ == "__main__":
    print("🤖 Bot avviato e in ascolto...")
    app.run_polling()

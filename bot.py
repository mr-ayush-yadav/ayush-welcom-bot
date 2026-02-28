from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os

TOKEN = os.getenv("8674710384:AAGZgdNyntNrSFECDmr8k8oEWnHtrYOrJ-E")

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        name = member.first_name
        username = member.username
        user_id = member.id
        
        message = f"""
✨ SRD DRAMA DISCUSSION ✨

🌟 Welcome {name} 🌟

👤 Username : @{username}
🆔 ID : {user_id}

You are now part of our community.
Stay connected with us.
Be respectful & stay active.

💖 Stay Active • Support Each Other • Spread Love 💖

— SRD Team
"""
        await update.message.reply_text(message)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
app.run_polling()
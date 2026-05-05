import logging
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import gspread
from google.oauth2.service_account import Credentials

TOKEN = "YOUR_BOT_TOKEN"

scope = ["https://www.googleapis.com/auth/spreadsheets"]
creds = Credentials.from_service_account_file("credentials.json", scopes=scope)
client = gspread.authorize(creds)

sheet = client.open("Fitness Data").sheet1

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot is working ?")

async def save(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user.first_name
    msg = update.message.text

    sheet.append_row([str(datetime.now()), user, msg])
    await update.message.reply_text("Saved to sheet ?")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("save", save))

app.run_polling()
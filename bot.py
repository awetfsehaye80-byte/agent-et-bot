
import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
AGENT_ID = 8697347468

MENU = [
    ["👥 Users", "🔎 Search User ID"],
    ["💰 Deposit", "➖ Deduct"],
    ["📤 Withdrawals", "📋 User History"],
    ["💬 Support", "📊 Reports"],
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id != AGENT_ID:
        await update.message.reply_text("⛔ Access denied.")
        return

    await update.message.reply_text(
        "🤖 Welcome to Agent ET!\n\n"
        "Agent Control Panel",
        reply_markup=ReplyKeyboardMarkup(
            MENU,
            resize_keyboard=True
        ),
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)


def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured.")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", menu))

    app.run_polling()


if __name__ == "__main__":
    main()

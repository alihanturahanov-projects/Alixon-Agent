import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

# --- Sozlamalar ---
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# Tokenni environment variable orqali olamiz (kodga yozmaymiz — xavfsizlik uchun)
BOT_TOKEN = os.environ.get("BOT_TOKEN")

# --- Ma'lumot (o'zgartirmoqchi bo'lsang shu yerdan o'zgartir) ---
USER_INFO = {
    "ism": "Alixon",
    "familiya": "To'raxonov",
    "tugilgan_sana": "18.10.2012",
    "qayerda o'qiydi": "English Dom",
    "nimani o'rganmoqda":"IT Frontend",
    "Alixon bilan bog'lanish":"@ST_AA4",
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Men Alixonning shaxsiy botiman.\n"
        "Buyruqlar:\n"
        "/about - men haqimda ma'lumot\n"
        "/help - yordam"
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        f"👤 Ism: {USER_INFO['ism']}\n"
        f"📛 Familiya: {USER_INFO['familiya']}\n"
        f"🎂 Tug'ilgan sana: {USER_INFO['tugilgan_sana']}"
    )
    await update.message.reply_text(text)


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Mavjud buyruqlar:\n"
        "/start - botni ishga tushirish\n"
        "/about - shaxsiy ma'lumot\n"
        "/help - shu yordam matni"
    )


def main():
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN topilmadi! Environment variable sifatida qo'shing."
        )

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("help", help_cmd))

    print("Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()

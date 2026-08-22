import os
import logging

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

# python-dotenv faqat lokal (VS Code) rivojlantirish uchun kerak.
# Renderda bu paket bo'lmasa ham xatolik chiqmasin deb try/except ichiga olindi —
# chunki Renderda BOT_TOKEN allaqachon "Environment" bo'limidan keladi.
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

# --- Logging sozlamalari ---
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# --- Tokenni environment variable orqali olamiz (kodga hech qachon yozmaymiz) ---
BOT_TOKEN = os.environ.get("BOT_TOKEN")

# --- Shaxsiy ma'lumot (kerak bo'lsa shu yerdan o'zgartiring) ---
USER_INFO = {
    "ism": "Alixon",
    "familiya": "To'raxonov",
    "tugilgan_sana": "18.10.2012",
    "maktab": "English Dom",
    "yonalish": "IT Frontend",
    "kontakt": "@ST_AA4",
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Salom! Men Alixonning shaxsiy botiman.\n\n"
        "Buyruqlar:\n"
        "/about - men haqimda ma'lumot\n"
        "/help - yordam"
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        f"👤 Ism: {USER_INFO['ism']}\n"
        f"📛 Familiya: {USER_INFO['familiya']}\n"
        f"🎂 Tug'ilgan sana: {USER_INFO['tugilgan_sana']}\n"
        f"🏫 Qayerda o'qiydi: {USER_INFO['maktab']}\n"
        f"💻 Nimani o'rganmoqda: {USER_INFO['yonalish']}\n"
        f"📞 Bog'lanish: {USER_INFO['kontakt']}"
    )
    await update.message.reply_text(text)


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Mavjud buyruqlar:\n"
        "/start - botni ishga tushirish\n"
        "/about - shaxsiy ma'lumot\n"
        "/help - shu yordam matni"
    )


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Xatolik yuz berdi: %s", context.error, exc_info=context.error)


def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN topilmadi! .env faylga yoki hosting saytining "
            "Environment Variables bo'limiga BOT_TOKEN qo'shing."
        )

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_error_handler(error_handler)

    logger.info("Bot ishga tushdi...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()

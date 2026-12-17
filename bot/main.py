import logging
import asyncio
from telegram.ext import Application, CommandHandler

from config import BOT_TOKEN
from handlers import start, help_command, templates, caption

# لاگ برای دیباگ
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def main():
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("⚠️  لطفاً توکن ربات رو توی bot/config.py یا فایل .env تنظیم کن")
        return

    app = Application.builder().token(BOT_TOKEN).build()

    # ثبت دستورات
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("templates", templates))
    app.add_handler(CommandHandler("caption", caption))

    print("🤖 ربات در حال اجراست...")
    print("برای توقف Ctrl + C بزن")

    # رفع مشکل event loop در پایتون‌های جدید
    try:
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    except AttributeError:
        pass  # برای سیستم‌عامل‌های غیر ویندوز

    app.run_polling(allowed_updates=["message"], drop_pending_updates=True)


if __name__ == "__main__":
    main()

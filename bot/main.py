import logging
import asyncio
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ConversationHandler,
    filters,
)

from config import BOT_TOKEN
from handlers import (
    start,
    help_command,
    templates,
    caption_start,
    button_handler,
    receive_topic,
    cancel,
    WAITING_FOR_TOPIC,
)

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

    # ConversationHandler برای کپشن‌ساز
    caption_conv = ConversationHandler(
        entry_points=[
            CommandHandler("caption", caption_start),
            CallbackQueryHandler(button_handler, pattern="^start_caption$"),
            CallbackQueryHandler(button_handler, pattern="^capstyle_"),
        ],
        states={
            WAITING_FOR_TOPIC: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, receive_topic),
                CallbackQueryHandler(button_handler, pattern="^capstyle_"),
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
        allow_reentry=True,
    )

    # ثبت هندلرها
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("templates", templates))
    app.add_handler(caption_conv)
    app.add_handler(CallbackQueryHandler(button_handler))

    print("🤖 ربات سطح متوسط در حال اجراست...")
    print("برای توقف Ctrl + C بزن")

    try:
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    except AttributeError:
        pass

    app.run_polling(allowed_updates=["message", "callback_query"], drop_pending_updates=True)


if __name__ == "__main__":
    main()

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

# کپشن‌های آماده (سطح پایه)
SAMPLE_CAPTIONS = [
    "✨ محتوای جدید آماده‌ست! نظرتون چیه؟\n\n#محتوا #اینستاگرام #طراحی",
    "🔥 امروز یه پست خاص براتون داریم.\nذخیره کنید و برای دوستاتون بفرستید!\n\n#فروش #برندینگ",
    "💡 نکته روز:\nکیفیت طراحی = اعتماد بیشتر مشتری\n\n#طراحی #کسب_و_کار",
]

# تمپلیت‌های نمونه (فعلاً متنی)
TEMPLATES = {
    "post_sale": "تمپلیت پست فروش - سایز مربع (1080x1080)",
    "story_daily": "تمپلیت استوری روزانه - سایز ۹:۱۶",
    "highlight": "کاور هایلایت ساده",
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = (
        f"سلام {user.first_name} 👋\n\n"
        "به ربات **Social Media Kit** خوش اومدی.\n"
        "با این ربات می‌تونی تمپلیت‌های اینستاگرام و کپشن آماده بگیری.\n\n"
        "دستورات موجود:\n"
        "/templates - لیست تمپلیت‌ها\n"
        "/caption - پیشنهاد کپشن\n"
        "/help - راهنما"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📖 راهنمای ربات:\n\n"
        "/start - شروع مجدد\n"
        "/templates - مشاهده تمپلیت‌های موجود\n"
        "/caption - گرفتن یک کپشن آماده\n\n"
        "نسخه فعلی: سطح پایه (Basic)"
    )
    await update.message.reply_text(text)


async def templates(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "🎨 تمپلیت‌های موجود:\n\n"
    for key, desc in TEMPLATES.items():
        text += f"• `{key}` → {desc}\n"
    text += "\n(در نسخه‌های بعدی فایل واقعی تمپلیت‌ها اضافه می‌شه)"
    await update.message.reply_text(text, parse_mode="Markdown")


async def caption(update: Update, context: ContextTypes.DEFAULT_TYPE):
    import random
    chosen = random.choice(SAMPLE_CAPTIONS)
    await update.message.reply_text(
        f"📝 کپشن پیشنهادی:\n\n{chosen}\n\n"
        "می‌تونی کپی کنی و استفاده کنی."
    )

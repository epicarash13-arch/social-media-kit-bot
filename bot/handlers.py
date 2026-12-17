from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes, ConversationHandler
import random

# ==================== داده‌ها ====================

TEMPLATES = {
    "فروش": [
        "پست فروش محصول - مربع ۱۰۸۰×۱۰۸۰",
        "استوری تخفیف ویژه - ۹:۱۶",
        "پست معرفی محصول جدید",
    ],
    "روزانه": [
        "استوری روزانه انگیزشی",
        "پست نکته روز",
        "استوری پشت‌صحنه کار",
    ],
    "هایلایت": [
        "کاور هایلایت درباره ما",
        "کاور هایلایت نظرات مشتریان",
        "کاور هایلایت محصولات",
    ],
}

CAPTION_TEMPLATES = {
    "فروش": [
        "🔥 {topic}\n\nفقط برای مدت محدود!\nهمین الان اقدام کن.\n\n#فروش #تخفیف #فرصت",
        "✨ معرفی ویژه:\n{topic}\n\nکیفیت بالا + قیمت مناسب\nلینک در بایو 👆\n\n#محصول #خرید",
        "💥 {topic}\n\nاین فرصت رو از دست نده!\nذخیره کن و به دوستات بفرست.\n\n#پیشنهاد_ویژه",
    ],
    "انگیزشی": [
        "💡 {topic}\n\nهر روز یک قدم به جلو.\nتو قوی‌تر از چیزی هستی که فکر می‌کنی.\n\n#انگیزه #موفقیت",
        "🌱 {topic}\n\nپیشرفت آهسته ولی مداوم، نتیجه می‌ده.\n\n#رشد #تلاش",
    ],
    "عمومی": [
        "✨ {topic}\n\nنظرتون چیه؟ کامنت بذارید 👇\n\n#محتوا #اینستاگرام",
        "📌 {topic}\n\nذخیره کنید تا بعداً بخونید.\n\n#آموزشی #مفید",
    ],
}

# حالت مکالمه برای کپشن‌ساز
WAITING_FOR_TOPIC = 1


# ==================== دستورات اصلی ====================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = [
        [
            InlineKeyboardButton("🎨 تمپلیت‌ها", callback_data="show_templates"),
            InlineKeyboardButton("📝 کپشن‌ساز", callback_data="start_caption"),
        ],
        [
            InlineKeyboardButton("❓ راهنما", callback_data="show_help"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    text = (
        f"سلام {user.first_name} 👋\n\n"
        "به ربات **Social Media Kit** (سطح متوسط) خوش اومدی.\n\n"
        "با دکمه‌های زیر شروع کن یا از دستورات استفاده کن."
    )
    await update.message.reply_text(text, reply_markup=reply_markup, parse_mode="Markdown")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📖 راهنمای ربات (سطح متوسط):\n\n"
        "/start - شروع و منوی اصلی\n"
        "/templates - مشاهده تمپلیت‌ها بر اساس دسته\n"
        "/caption - ساخت کپشن با موضوع دلخواه\n"
        "/help - همین راهنما\n\n"
        "✨ امکانات جدید:\n"
        "• دسته‌بندی تمپلیت‌ها\n"
        "• کپشن‌ساز موضوعی\n"
        "• دکمه‌های شیشه‌ای"
    )
    await update.message.reply_text(text)


async def templates(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = []
    for category in TEMPLATES.keys():
        keyboard.append([InlineKeyboardButton(f"📁 {category}", callback_data=f"cat_{category}")])

    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🎨 دسته‌بندی تمپلیت‌ها:\nیکی رو انتخاب کن:",
        reply_markup=reply_markup
    )


async def caption_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("فروش", callback_data="capstyle_فروش"),
            InlineKeyboardButton("انگیزشی", callback_data="capstyle_انگیزشی"),
        ],
        [
            InlineKeyboardButton("عمومی", callback_data="capstyle_عمومی"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "📝 کپشن‌ساز\n\nاول سبک کپشن رو انتخاب کن:",
        reply_markup=reply_markup
    )
    return WAITING_FOR_TOPIC


# ==================== Callback ها ====================

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "show_templates":
        keyboard = []
        for category in TEMPLATES.keys():
            keyboard.append([InlineKeyboardButton(f"📁 {category}", callback_data=f"cat_{category}")])
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🎨 دسته‌بندی تمپلیت‌ها:\nیکی رو انتخاب کن:",
            reply_markup=reply_markup
        )

    elif data == "show_help":
        text = (
            "📖 راهنمای ربات (سطح متوسط):\n\n"
            "/start - شروع و منوی اصلی\n"
            "/templates - مشاهده تمپلیت‌ها\n"
            "/caption - ساخت کپشن با موضوع\n"
            "/help - راهنما\n\n"
            "از دکمه‌ها هم می‌تونی استفاده کنی."
        )
        await query.edit_message_text(text)

    elif data == "start_caption":
        keyboard = [
            [
                InlineKeyboardButton("فروش", callback_data="capstyle_فروش"),
                InlineKeyboardButton("انگیزشی", callback_data="capstyle_انگیزشی"),
            ],
            [
                InlineKeyboardButton("عمومی", callback_data="capstyle_عمومی"),
            ],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "📝 کپشن‌ساز\n\nاول سبک کپشن رو انتخاب کن:",
            reply_markup=reply_markup
        )

    elif data.startswith("cat_"):
        category = data.replace("cat_", "")
        items = TEMPLATES.get(category, [])
        text = f"📁 تمپلیت‌های دسته **{category}**:\n\n"
        for i, item in enumerate(items, 1):
            text += f"{i}. {item}\n"
        text += "\n(در نسخه‌های بعدی فایل واقعی اضافه می‌شه)"
        await query.edit_message_text(text, parse_mode="Markdown")

    elif data.startswith("capstyle_"):
        style = data.replace("capstyle_", "")
        context.user_data["caption_style"] = style
        await query.edit_message_text(
            f"سبک انتخابی: **{style}**\n\nحالا موضوع کپشن رو بنویس:\n(مثال: تخفیف ۲۰ درصدی کفش ورزشی)",
            parse_mode="Markdown"
        )
        return WAITING_FOR_TOPIC


async def receive_topic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    topic = update.message.text.strip()
    style = context.user_data.get("caption_style", "عمومی")

    templates = CAPTION_TEMPLATES.get(style, CAPTION_TEMPLATES["عمومی"])
    chosen = random.choice(templates)
    final_caption = chosen.format(topic=topic)

    keyboard = [
        [InlineKeyboardButton("🔄 کپشن جدید با همین موضوع", callback_data=f"recaption_{style}")],
        [InlineKeyboardButton("📝 کپشن جدید (موضوع دیگه)", callback_data="start_caption")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        f"📝 کپشن آماده شد:\n\n{final_caption}",
        reply_markup=reply_markup
    )
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("لغو شد. برای شروع دوباره /start بزن.")
    return ConversationHandler.END

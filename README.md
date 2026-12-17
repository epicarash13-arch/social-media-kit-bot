# Social Media Kit Bot

پکیج طراحی اینستاگرام + ربات تلگرام اختصاصی

## سطح فعلی: متوسط (Medium)

### امکانات فعلی
- منوی دکمه‌ای (Inline Keyboard)
- دسته‌بندی تمپلیت‌ها (فروش / روزانه / هایلایت)
- کپشن‌ساز موضوعی (کاربر موضوع می‌ده، ربات کپشن می‌سازه)
- سبک‌های مختلف کپشن (فروش، انگیزشی، عمومی)

## ساختار پروژه

```
social-media-kit-bot/
├── bot/
│   ├── main.py
│   ├── handlers.py
│   └── config.py
├── requirements.txt
└── README.md
```

## راه‌اندازی

1. توکن رو از @BotFather بگیر و توی `bot/.env` بذار:
   ```
   BOT_TOKEN=your_token_here
   ```

2. وابستگی‌ها:
   ```bash
   pip install -r requirements.txt
   ```

3. اجرا:
   ```bash
   python bot/main.py
   ```

## دستورات

- `/start` - منوی اصلی با دکمه
- `/templates` - تمپلیت‌ها بر اساس دسته
- `/caption` - کپشن‌ساز موضوعی
- `/help` - راهنما
- `/cancel` - لغو عملیات جاری

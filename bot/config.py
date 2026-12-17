import os
from dotenv import load_dotenv

load_dotenv()

# توکن ربات رو اینجا یا توی فایل .env بذار
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# اگه خواستی فقط خودت بتونی از ربات استفاده کنی، آیدی تلگرامت رو اینجا بذار
# ADMIN_IDS = [123456789]

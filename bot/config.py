import os
from pathlib import Path
from dotenv import load_dotenv

# لود کردن .env از همون پوشه‌ای که config.py توشه
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# اگه خواستی فقط خودت بتونی از ربات استفاده کنی، آیدی تلگرامت رو اینجا بذار
# ADMIN_IDS = [123456789]

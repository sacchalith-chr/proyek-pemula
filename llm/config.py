import os
from dotenv import load_dotenv as loadenv

loadenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")
MAX_TOKEN = int(os.getenv("MAX_TOKEN"))
MODEL = os.getenv("BASE_MODEL","deepseek-v4.1-flash-free")

ALIASES = {
    "gratis1": "deepseek-v4.1-flash-free",
    "gratis2": "deepseek-v4-flash-free",
    "ngobrol1": "kimi-k2.7",
    "kodingmurah": "kimi-k2.7-code-highspeed",
    "kodingsedang": "claude-haiku-5.5",
    "kodingberat": "claude-opus-5.5"
}
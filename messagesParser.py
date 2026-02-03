import json
from pathlib import Path

BASE_DIR = Path(__file__).parent

with open(BASE_DIR / "messages.json", "r", encoding="utf-8") as f:
    MESSAGES = json.load(f)

def get_message(key: str, lang: str = "en") -> str:
    parts = key.split('.')

    data = MESSAGES.get(lang, MESSAGES["en"])

    for part in parts:
        data = data.get(part)
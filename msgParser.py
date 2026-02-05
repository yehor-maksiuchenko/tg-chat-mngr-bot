import json
from pathlib import Path

BASE_DIR = Path(__file__).parent

with open(BASE_DIR / "data/messages.json", "r", encoding="utf-8") as f:
    MESSAGES = json.load(f)

def get_message(key: str, lang: str = "en") -> str:
    parts = key.split('.')

    data = MESSAGES.get(lang, MESSAGES["en"])

    for part in parts:
        data = data.get(part)
        if data is None:
            return f"[Missing key: {key}]"
        
    return data


def get_all_help_messages(lang: str = "en") -> dict:
    commands = MESSAGES[lang]["help"]["commands"]

    lines = []
    for command, description in commands.items():
        lines.append(f"`/{command}`\n{description}")

    help_text = "\n\n".join(lines)
    return help_text
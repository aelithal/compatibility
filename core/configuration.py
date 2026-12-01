from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / 'config' / 'settings.json'

def load_settings():
    return json.loads(CONFIG_PATH.read_text(encoding='utf-8'))

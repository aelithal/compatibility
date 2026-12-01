from pathlib import Path
import json


def load_settings():
    # Настройки хранятся рядом с проектом.
    config_path = Path('config/settings.json')
    return json.loads(config_path.read_text(encoding='utf-8'))

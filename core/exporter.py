from pathlib import Path

from core.configuration import BASE_DIR

def save_report(config, dataset, quantity, done, amount, requested_output=None):
    if requested_output:
        directory = Path(requested_output).expanduser().resolve()
    else:
        directory = BASE_DIR / 'reports'
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / f'{dataset}_summary.txt'
    text = (f"Отчёт: {config['title']}\n"
            f"Выборка: {dataset}\n"
            f"Всего записей: {quantity}\n"
            f"{config['done_label']}: {done}\n"
            f"{config['amount_label']}: {amount:.2f}\n")
    with destination.open('w', encoding='utf-8', newline='\n') as stream:
        stream.write(text)
    if not destination.is_file():
        raise OSError(f'файл отчёта не найден после записи: {destination}')
    return destination

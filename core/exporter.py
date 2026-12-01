from pathlib import Path


def save_report(config, dataset, quantity, done, amount, requested_output=None):
    destination = Path('reports\\' + dataset + '_summary.txt')
    text = (f"Отчёт: {config['title']}\n"
            f"Выборка: {dataset}\n"
            f"Всего записей: {quantity}\n"
            f"{config['done_label']}: {done}\n"
            f"{config['amount_label']}: {amount:.2f}\n")
    destination.write_text(text, encoding='cp1251')
    return destination

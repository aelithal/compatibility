import csv
DATE_FIELD = 'created'
STATUS_FIELD = 'stage'
AMOUNT_FIELD = 'weight'
DONE_STATUS = 'готово'
from datetime import datetime
from pathlib import Path


def load_rows(config, dataset):
    filename = config['datasets'][dataset].replace('/', '\\')
    with Path(filename).open('r', encoding='cp1251', newline='') as stream:
        return list(csv.DictReader(stream))


def summarize(rows):
    total = 0.0
    done = 0
    for row in rows:
        datetime.strptime(row[DATE_FIELD], '%Y-%m-%d')
        total += float(row[AMOUNT_FIELD])
        if row[STATUS_FIELD] == DONE_STATUS:
            done += 1
    return len(rows), done, total

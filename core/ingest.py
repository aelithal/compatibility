import csv
import io
from datetime import datetime

from core.configuration import BASE_DIR

DATE_FIELD = 'created'
STATUS_FIELD = 'stage'
AMOUNT_FIELD = 'weight'
DONE_STATUS = 'готово'
DATE_FORMAT = '%d/%m/%Y'
CSV_DELIMITER = ';'

def resolve_source(config, dataset):
    return BASE_DIR.joinpath(*config['datasets'][dataset].split('/'))

def decode_text(raw):
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return raw.decode('cp1252')

def load_rows(config, dataset):
    source = resolve_source(config, dataset)
    text = decode_text(source.read_bytes())
    return list(csv.DictReader(io.StringIO(text, newline=''), delimiter=CSV_DELIMITER))

def summarize(rows):
    total = 0.0
    done = 0
    for row in rows:
        datetime.strptime(row[DATE_FIELD].strip(), DATE_FORMAT)
        total += float(row[AMOUNT_FIELD].strip().replace(',','.'))
        if row[STATUS_FIELD].strip().casefold() == DONE_STATUS:
            done += 1
    return len(rows), done, total

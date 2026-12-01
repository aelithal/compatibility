import argparse
import sys

from core.configuration import load_settings
from core.ingest import load_rows, summarize, resolve_source
from core.exporter import save_report

def prepare_streams():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='replace')
        except AttributeError:
            pass

def main():
    prepare_streams()
    parser = argparse.ArgumentParser(description='Отчёт для внедрения')
    parser.add_argument('--dataset', choices=('current', 'archive'), default='current')
    parser.add_argument('--output-dir', default=None)
    arguments = parser.parse_args()
    try:
        config = load_settings()
        source = resolve_source(config, arguments.dataset)
        if not source.is_file():
            raise FileNotFoundError(f'исходный файл на найден: {source}')
        rows = load_rows(config, arguments.dataset)
        count, completed, total = summarize(rows)
        output = save_report(config, arguments.dataset, count, completed, total,
                             requested_output=arguments.output_dir)
        print(f'Отчёт сформирован: {output}')
        return 0
    except Exception as error:
        print(f'Сбой: {type(error).__name__}: {error}', file=sys.stderr)
        print('Отчёт не создан. Код завершения: 1', file=sys.stderr)
        return 1

if __name__ == '__main__':
    raise SystemExit(main())

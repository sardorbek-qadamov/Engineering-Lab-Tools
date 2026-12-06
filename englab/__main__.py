import argparse
import csv
import json
from . import summarize, calibrate, inspect_dimensions, print_cost


def read_columns(path, columns):
    with open(path, newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or any(c not in reader.fieldnames for c in columns):
            raise ValueError('Missing required CSV column(s): ' + ', '.join(columns))
        data = [[] for _ in columns]
        for row in reader:
            for i, col in enumerate(columns):
                try:
                    data[i].append(float(row[col]))
                except (ValueError, TypeError) as e:
                    raise ValueError(f'Invalid {col} on CSV line {reader.line_num}') from e
        return data


def main():
    parser = argparse.ArgumentParser(description='Educational engineering laboratory tools')
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('summary'); p.add_argument('csv'); p.add_argument('--column', default='value')
    p = sub.add_parser('calibrate'); p.add_argument('csv'); p.add_argument('--reference', default='reference'); p.add_argument('--indicated', default='indicated')
    p = sub.add_parser('inspect'); p.add_argument('csv'); p.add_argument('--column', default='value'); p.add_argument('--nominal', type=float, required=True); p.add_argument('--tolerance', type=float, required=True)
    p = sub.add_parser('print-cost')
    for name in ('grams','price-per-kg','hours','watts','electricity-price'):
        p.add_argument('--'+name, type=float, required=True)
    a = parser.parse_args()
    try:
        if a.command == 'summary': result = summarize(*read_columns(a.csv,[a.column]))
        elif a.command == 'calibrate': result = calibrate(*read_columns(a.csv,[a.reference,a.indicated]))
        elif a.command == 'inspect': result = inspect_dimensions(*read_columns(a.csv,[a.column]),a.nominal,a.tolerance)
        else: result = print_cost(a.grams,a.price_per_kg,a.hours,a.watts,a.electricity_price)
    except (ValueError, OSError) as e:
        parser.error(str(e))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
  

import os
import json
import argparse


def main(data_path, report_path):
    sum_pages = 0
    result = {"total_books": 0, "pages_range": {"min": 10000, "max": 0, "avg": 0}}
    with open(data_path, 'r') as f:
        data = json.load(f)
        result['total_books'] = len(data['books'])
        for obj in data['books']:
            sum_pages += obj['pages']
            result['pages_range']['min'] = obj['pages'] if result['pages_range']['min'] > obj['pages'] else result['pages_range']['min']
            result['pages_range']['max'] = obj['pages'] if result['pages_range']['max'] < obj['pages'] else \
            result['pages_range']['max']
    result['pages_range']['avg'] = sum_pages / result['total_books']

    with open(report_path, 'w') as f:
        json.dump(result, f)
    print(result)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--data_path', type=str, default='data.json', help='Please set datasets path.')
    parser.add_argument('--report_path', type=str, default='result.json', help='Please set target report path.')
    args = parser.parse_args()
    main(args.data_path, args.report_path)

import os
import csv
import argparse


def main(data_path, report_path):
    result = {}
    result_columns = ['storage_id', 'total_items_price']
    with open(data_path, 'r') as f:
        reader = csv.DictReader(f)
        for data in reader:
            if data['storage_id'] not in result:
                result[data['storage_id']] = float(data['price']) * float(data['stock'])
            else:
                result[data['storage_id']] += float(data['price']) * float(data['stock'])
    r = [[key, value] for key, value in result.items()]
    with open(report_path, 'w', encoding='utf-8') as f:
        write = csv.writer(f)
        write.writerow(result_columns)
        write.writerows(r)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--data_path', type=str, default='data.csv', help='Please set datasets path.')
    parser.add_argument('--report_path', type=str, default='result.csv', help='Please set target report path.')
    args = parser.parse_args()
    main(args.data_path, args.report_path)

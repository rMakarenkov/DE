import os
import csv
import argparse


def main(data_path, report_path):
    target = {}
    target_columns = ['job_title', 'avg_salary']
    with open(data_path, 'r') as f:
        file = csv.DictReader(f)
        for row in file:
            if row['job_title'] not in target:
                target[row['job_title']] = {'salary': int(row['salary']),  'count': 1}
            else:
                target[row['job_title']]['count'] += 1
                target[row['job_title']]['salary'] += int(row['salary'])
    result = [{'job_title': key, 'avg_salary': int(value['salary']) / value['count']} for key, value in target.items()]
    with open(report_path, 'w') as f:
        writer = csv.DictWriter(f, fieldnames=target_columns, delimiter=',')
        writer.writeheader()
        writer.writeheader()
        writer.writerows(result)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--data_path', type=str, default='data.csv', help='Please set datasets path.')
    parser.add_argument('--report_path', type=str, default='result.csv', help='Please set target report path.')
    args = parser.parse_args()
    main(args.data_path, args.report_path)

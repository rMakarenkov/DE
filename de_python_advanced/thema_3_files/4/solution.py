import os
import yaml
import argparse


def main(data_path, result_path):
    result = {'servers_report': {
        'count': 0,
        'total_cores': 0,
        'total_ram':0,
        'total_storages': 0
    }}
    with open(data_path, 'r') as f:
        data = yaml.safe_load(f)
        for obj in data['servers']:
            result['servers_report']['count'] += 1
            result['servers_report']['total_cores'] += obj['specs']['cpu']['cores']
            result['servers_report']['total_ram'] += obj['specs']['ram']
            result['servers_report']['total_storages'] += obj['specs']['hdd']['size']
    with open(result_path, 'w') as f:
        yaml.dump(result, f)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--data_path', type=str, default='data.yaml', help='Please set data path.')
    parser.add_argument('--result_path', type=str, default='result.yaml', help='Please set result path.')
    args = parser.parse_args()
    main(args.data_path, args.result_path)

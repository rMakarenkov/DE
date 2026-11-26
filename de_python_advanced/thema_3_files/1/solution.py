import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--count', type=int)
parser.add_argument('--result_path', type=str)
values = parser.parse_args()

with open(values.result_path, '+w') as f:
    for i in range(0, values.count):
        f.write(str(i) + '\n')

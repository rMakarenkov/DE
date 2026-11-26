import yaml

with open('config2.yaml', 'r') as f:
    data = yaml.safe_load(f)

print(data)
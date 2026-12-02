import csv
import argparse
from dataclasses import dataclass
from dataclasses_json import dataclass_json
import pandas as pd

@dataclass_json
@dataclass
class Transaction:
    id: str
    user_id: str
    product_id: str
    price_usd: float

@dataclass_json
@dataclass
class TransactionList:
    transactions: list[Transaction]


def main(data_path, report_path):
    with open(data_path, 'r') as f:
        t_list: TransactionList = TransactionList.schema().loads(f.read())
        df = pd.DataFrame(t_list.transactions)
        df = df.drop_duplicates(subset=['id'])
        g_df = df.groupby('user_id').agg(
            min_price_usd=('price_usd', 'min'),
            max_price_usd=('price_usd', 'max'),
            avg_price_usd=('price_usd', 'mean'),
            best_product_id=('product_id', lambda s: s.value_counts(sort=False).idxmax())
        ).round({
            'avg_price_usd': 2,
            'min_price_usd': 2,
            'max_price_usd': 2
        })
        g_df.to_csv(report_path, index=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--data_path', type=str, default='transactions.json', help='Please set datasets path.')
    parser.add_argument('--report_path', type=str, default='report.csv', help='Please set report path.')
    args = parser.parse_args()
    data_path = args.data_path
    report_path = args.report_path
    main(data_path, report_path)


import pandas as pd

df = pd.DataFrame(data={
    'user_id': [1, 2, 3, 1, 2, 3, 1, 2, 3],
    'payment': [10, 20, 30, 40, 50, 60, 70, 80, 90],
})
print(df.head())

g_df = df.groupby('user_id', as_index=False).agg(
    min_payment=('payment', 'min'),
    max_payment=('payment', 'max'),
    mean_payment=('payment', 'mean')
)
print(g_df.head())

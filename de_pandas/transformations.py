import pandas as pd

df = pd.DataFrame(data={
    'country': ['Russia', 'Belarus', 'Ukraine'],
    'population': [143.5, 17.4, 50.0],
    'square': [2724902, 17125191, 207600]
}, index=['ru', 'bk', 'uk'])
print(df.head())
print(df.iloc[0])
print(df.loc['ru'])

print('\n')

print(df[df['population'] > 100][['country', 'square']])

df['density'] = df['population'] / df['square'] * 1000000
print(df.head())
import pandas as pd

df = pd.DataFrame(
    data={
        'id': [1, 2, 3, 4, 5],
        'name': ['Tom', 'John', 'John', 'Jenya', 'Alex'],
        'surname': ['Tom', 'John', 'John', 'Jenya', 'Alex'],
        'salary': [100, 200, 300, 400, 500]
    },
    index=['a', 'b', 'c', 'd', 'e']
)
print(df.head())

# df.to_<format> - запись
# df.read_<format> - чтение

df.to_csv('df.csv', index=False)
new_df = pd.read_csv('df.csv')
print(new_df.head())

# Доступ к элементам

print(df['name'].str.upper())
print(df.iloc[0])  # вытаскиваем конкретный элемент df
print(df.loc['a'])  # обращение по index


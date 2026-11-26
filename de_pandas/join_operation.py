import pandas as pd
import pandasql as ps

df = pd.DataFrame(data={
    'lkey': [1, 2, 3, 4],
    'values': [10, 25, 30, 40]
})
df_2 = pd.DataFrame(data={
    'fkey': [1, 2, 5, 6],
    'values': [10, 20, 30, 40]}
)

df_inner = df.merge(df_2, left_on='lkey', right_on='fkey', how='inner')
print(df_inner)

df_cross = df.merge(df_2, how='cross')
print(df_cross)

result = ps.sqldf(query = "SELECT * FROM df WHERE lkey >= 3")
print(result)
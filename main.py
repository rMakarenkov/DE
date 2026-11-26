import pandas as pd

df = pd.DataFrame({
    "col1": [1, 2, 3],
    "col2": [4, 5, 6]
}, index=["a", "b", "c"])


print(df.loc["a", "col1"])
print(df.loc[:, "col1"])
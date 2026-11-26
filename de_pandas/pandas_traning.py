from cgi import print_directory

import pandas as pd

series = pd.Series(data=[1, 2, 3, 4, 5],
                   index=['a', 'b', 'c', 'd', 'e'])
print(series, type(series), series.values, series.index.values)

print(series.iloc[0])  # 1
print(series.loc['a'])  # 1

# Математические операции
res = series + 1
res = res * 2
print(res)

# Фильтрация

s = pd.Series(data=[1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
print(s[s > 3])  # 4 5

##########################################

df = pd.DataFrame(data={'series1': [1, 2, 3, 4, 5], 'series2': [1, 2, 3, 4, 5], 'series3': s},
                  index=['a', 'b', 'c', 'd', 'e']),
print(df)
# (   series1  series2  series3
# a        1        1        1
# b        2        2        2
# c        3        3        3
# d        4        4        4
# e        5        5        5,)

df2 = pd.DataFrame(data=[[1,2,3,4], [5,6,7,8], [9,10,11,12], [13,14,15,16]], index=['a', 'b', 'c', 'd'],
                   columns=['one', 'two', 'three', 'four'])

print(df2)
#    one  two  three  four
# a    1    2      3     4
# b    5    6      7     8
# c    9   10     11    12
# d   13   14     15    16

df2_2 = df2.T
print(df2_2)
#        a  b   c   d
# one    1  5   9  13
# two    2  6  10  14
# three  3  7  11  15
# four   4  8  12  16
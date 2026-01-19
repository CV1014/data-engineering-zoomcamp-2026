import sys

import pandas as pd

print('arguments',sys.argv)

month = int(sys.argv[1])

print(f'Loading data for month: {month}')

df = pd.DataFrame({
    "day": [1,2],
    "numPassengers": [3,4]
})
df['month'] = month

print(df.head())
df.to_parquet(f"output_{month}.parquet")
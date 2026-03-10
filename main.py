import pandas as pd

df = pd.read_csv('data.csv')
print("Rows:", len(df))
print("Columns:", list(df.columns))
print("Summary:")
print(df.describe())
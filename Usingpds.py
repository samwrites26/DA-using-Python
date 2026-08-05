import pandas as pd

df = pd.read_csv("Salaries.csv")

print("First 5 Rows")
print(df.head())

print("\nFirst 10 Rows")
print(df.head(10))

print("\nFirst 2 Rows")
print(df.head(2))

print("\nLast 5 Rows")
print(df.tail())

print("\nLast 10 Rows")
print(df.tail(10))

print("\nLast 2 Rows")
print(df.tail(2))
print("\nShape of Dataset")
print(df.shape)
print("\nDataset Information")
df.info()
print("\nStatistical Summary")
print(df.describe())
print(df["BasePay"].max())
print(df["BasePay"].min())
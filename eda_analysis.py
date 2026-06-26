import pandas as pd

data = {
    "Total_Bill": [16.99, 10.34, 21.01, 23.68, 24.59]
}

df = pd.DataFrame(data)

print("First 5 Rows:")
print(df.head())

print("\nStatistics:")
print(df.describe())

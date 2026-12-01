import pandas as pd

df = pd.read_csv("E:\day6\csv\products.csv")

filtered = df[df['Price'] > 5000]

print("Products with Price > 5000:")
print(filtered)
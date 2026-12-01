import pandas as pd

df = pd.read_csv("E:\day6\csv\marks.csv")

# Average of Maths
avg_maths = df['Maths'].mean()
print("Average Marks in Maths:", avg_maths)

topper_index = df['Maths'].idxmax()
topper = df.loc[topper_index]

print("\nTopper in Maths:")
print(topper)
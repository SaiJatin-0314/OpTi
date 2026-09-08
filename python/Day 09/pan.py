import pandas as pd

data = {
    "Area" : [1000, 1500, 2000, 2500, 3000],
    "Bedrooms" : [2, 3, 3, 4, 5],
    "Price" : [50, 75, 90, 120, 150]
}

df = pd.DataFrame(data)
print(df)
#print(df.head(3))
#print(df.describe())

print(df.iloc[0])
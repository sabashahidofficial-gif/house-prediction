import pandas as pd

data = {
    "area": [2600, 3000, 3200, 3600, 4000, 4100, 4200, 4400, 4600, 4800],
    "bedrooms": [3, 4, 3, 4, 5, 5, 4, 5, 6, 6],
    "bathrooms": [2, 3, 3, 3, 4, 4, 3, 5, 5, 5],
    "price": [550000, 565000, 610000, 680000, 725000, 750000, 810000, 850000, 900000, 950000]
}

df = pd.DataFrame(data)
df.to_csv("data.csv", index=False)

print("✅ data.csv file created successfully!")
print(df)

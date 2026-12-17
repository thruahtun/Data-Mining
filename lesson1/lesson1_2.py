import pandas as pd


data = {
    "customer_id": [101, 102, 103, 104],
    "age": [24, 25, 28, 31],
    "drink": ["Latte", "Mocha", "Expresso", "Latte"],
    "spending": [4500, 5000, 3000, 9000],
    "member": [True, False, True, True],
    "satisfaction": ["High", "Medium", "Low", "High"],
    "temperature": [25.5, 28.0, 26.5, 30.2]
}

df = pd.DataFrame(data)

print("===== DATASET =====")
print(df)

print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== DATASET TYPES =====")
print(df.dtypes)

print("\n===== ATTRIBUTES =====")
print(df.columns.to_list())
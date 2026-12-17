from lesson1_2 import df

attribute_types = {
    "customer_id": "Nominal",
    "age": "Ratio",
    "drink": "Nominal",
    "spending": "Ratio",
    "member": "Binary",
    "satisfaction": "Ordinal",
    "temperature": "Interval"
}


print("\n===== ATTRIBUTES TYPES =====")

for column in df.columns:
    print(f"{column}: {attribute_types[column]}")


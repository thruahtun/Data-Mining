from lesson1_2 import df

# Binary Encoded
df["member_encoded"] = df["member"].astype(int)

# Ordinal Encoded
satisfaction_mapping = {
    "Low": 1,
    "Medium": 2,
    "High": 3
}

df["satisfaction_encoded"] = df["satisfaction"].map(satisfaction_mapping)


print(df[
    [
        "member",
        "member_encoded",
        "satisfaction",
        "satisfaction_encoded"
    ]
])
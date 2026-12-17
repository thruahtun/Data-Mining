
transactions = [
    ["Latte", "Cake"],
    ["Latte", "Cake"],
    ["Espresso"],
    ["Latte", "Donut"],
    ["Latte", "Cake"]
]

latte_count = 0
latte_cake_count = 0

for transaction in transactions:
    if "Latte" in transaction:
        latte_count += 1

        if "Cake" in transaction:
            latte_cake_count += 1

confidence = latte_cake_count / latte_count

print("Latte Customers: ", latte_count)
print("Latte & Cake Customers: ", latte_cake_count)

print("Confidence: ", confidence * 100 , "%")
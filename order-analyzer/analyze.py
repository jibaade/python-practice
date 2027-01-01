import csv

total = 0
with open("orders.csv") as f:
    for row in csv.DictReader(f):
        total += int(row["quantity"]) * float(row["price"])

print(f"Total revenue: ${total:.2f}")

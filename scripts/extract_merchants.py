"""
Extract unique merchants from transactions.csv and save as merchants.csv
"""
import csv

merchants = {}  # merchant_name -> category
merchant_id = 1

with open("transactions.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["merchant"]
        if name not in merchants:
            merchants[name] = {
                "merchant_id": merchant_id,
                "merchant_name": name,
                "category": row["category"],
            }
            merchant_id += 1

with open("merchants.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["merchant_id", "merchant_name", "category"])
    writer.writeheader()
    writer.writerows(merchants.values())

print(f"Extracted {len(merchants)} unique merchants -> merchants.csv")

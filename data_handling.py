
import json
import csv

# Reading JSON file
print("===== JSON DATA =====")

with open("products.json", "r") as file:
    products = json.load(file)

for product in products:
    print(product["name"], product["price"])

# Reading CSV file
print("\n===== CSV DATA =====")

with open("products.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["name"], row["price"])

print("\nJSON AND CSV COMPLETED!")


# ShopSense - Python Collections

# 1. LIST
products = ["Laptop", "Mobile", "Notebook", "Keyboard"]
print("PRODUCT LIST:", products)

# 2. DICTIONARY
product_details = {
    "Laptop": 45000,
    "Mobile": 18000,
    "Notebook": 50,
    "Keyboard": 1200
}
print("\nPRODUCT DETAILS:", product_details)

# 3. SET
categories = {"Electronics", "Stationery", "Electronics"}
print("\nUNIQUE CATEGORIES:", categories)

# 4. TUPLE
prices = (45000, 18000, 50, 1200)
print("\nPRODUCT PRICES:", prices)

# 5. MUTABILITY
products.append("Mouse")
print("\nAFTER ADDING PRODUCT:", products)

# 6. IMMUTABILITY
print("\nTUPLE CANNOT BE MODIFIED DIRECTLY")

print("\nTotal Products:", len(products))
print("Total Categories:", len(categories))

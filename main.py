
from models import Category, Price, Rating, Product

# Creating categories
electronics = Category(1, "Electronics")
stationery = Category(2, "Stationery")

# Creating sample products
products = [
    Product(1, "Laptop", electronics, Price(45000), 5, Rating(4.5, 120)),
    Product(2, "Mobile", electronics, Price(18000), 10, Rating(4.2, 90)),
    Product(3, "Notebook", stationery, Price(50), 30, Rating(4.0, 45)),
    Product(4, "Keyboard", electronics, Price(1200), 8, Rating(4.3, 60)),
    Product(5, "Pen", stationery, Price(20), 50, Rating(4.1, 35))
]

# Displaying product details
print("===== SHOP SENSE PRODUCT CATALOGUE =====")

for product in products:
    print("--------------------------------")
    print("Product ID:", product.product_id)
    print("Name:", product.name)
    print("Category:", product.category.category_name)
    print("Price:", product.price.amount, product.price.currency)
    print("Quantity:", product.quantity)
    print("Rating:", product.rating.score)

print("--------------------------------")
print("Total Products:", len(products))

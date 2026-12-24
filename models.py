
from dataclasses import dataclass, field


# Category Model
@dataclass
class Category:
    category_id: int
    category_name: str


# Price Model
@dataclass
class Price:
    amount: float
    currency: str = "INR"


# Rating Model
@dataclass
class Rating:
    score: float
    review_count: int


# Product Model
@dataclass
class Product:
    product_id: int
    name: str
    category: Category
    price: Price
    quantity: int
    rating: Rating


# Cart Item Model
@dataclass
class CartItem:
    product: Product
    quantity: int


# Cart Model
@dataclass
class Cart:
    cart_id: int
    items: list[CartItem] = field(default_factory=list)


# Order Model
@dataclass
class Order:
    order_id: int
    cart: Cart
    total_amount: float
    status: str = "Pending"

# Cart Item Model
@dataclass
class CartItem:
    product: Product
    quantity: int


# Cart Model
@dataclass
class Cart:
    cart_id: int
    items: list[CartItem] = field(default_factory=list)


# Order Model
@dataclass
class Order:
    order_id: int
    cart: Cart
    total_amount: float
    status: str = "Pending"

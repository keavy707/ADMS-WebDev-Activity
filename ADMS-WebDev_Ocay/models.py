from sqlmodel import Field , SQLModel
from datetime import datetime

class Customer(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    email: str
    city: str | None = None

class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    price: float
    stock_quantity: int

class Order(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    # Foreign Key linking to the Customer who placed the order
    customer_id: int = Field(foreign_key="customer.id")

    # Foreign Key linking to the Product that was ordered
    product_id: int = Field(foreign_key="product.id")

    quantity: int
    order_date: datetime | None = Field(default_factory=datetime.now)
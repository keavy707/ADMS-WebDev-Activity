from fastapi import FastAPI, HTTPException, status
from sqlmodel import Session, select
from contextlib import asynccontextmanager

from models import Customer, Product, Order # Import all three models
from database import create_db_and_tables , engine

# --- Lifespan Event and Setup ---

@asynccontextmanager
async def lifespan(app: FastAPI):
    # This runs once on startup to create the database tables
    create_db_and_tables()
    print("E-commerce Database and tables created.")
    yield


app = FastAPI(lifespan=lifespan)


#Customer CRUD Operations

# CREATE Customer
@app.post("/customers", response_model=Customer, status_code=status.HTTP_201_CREATED)
async def create_customer(customer: Customer):
    with Session(engine) as session:
        session.add(customer)
        session.commit()
        session.refresh(customer)
        return customer

# READ All Customers
@app.get("/customers", response_model=list[Customer])
async def read_customers():
    with Session(engine) as session:
        results = session.exec(select(Customer)).all()
        return results

# UPDATE Customer
@app.put("/customers/{id}", response_model=Customer)
async def update_customer(id: int, customer: Customer):
    with Session(engine) as session:
        db_cust = session.get(Customer, id)
        if not db_cust:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Customer with id {id} not found")

        db_cust.name = customer.name
        db_cust.email = customer.email
        db_cust.city = customer.city

        session.add(db_cust)
        session.commit()
        session.refresh(db_cust)
        return db_cust

# DELETE Customer
@app.delete("/customers/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_customer(id: int):
    with Session(engine) as session:
        cust = session.get(Customer, id)
        if not cust:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Customer with id {id} not found")

        session.delete(cust)
        session.commit()
        # Returns 204 No Content on successful deletion
        return



#Product CRUD Operations

# CREATE Product
@app.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED)
async def create_product(product: Product):
    with Session(engine) as session:
        session.add(product)
        session.commit()
        session.refresh(product)
        return product

# READ All Products
@app.get("/products", response_model=list[Product])
async def read_products():
    with Session(engine) as session:
        results = session.exec(select(Product)).all()
        return results

# UPDATE Product
@app.put("/products/{id}", response_model=Product)
async def update_product(id: int, product: Product):
    with Session(engine) as session:
        db_prod = session.get(Product, id)
        if not db_prod:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Product with id {id} not found")

        db_prod.name = product.name
        db_prod.price = product.price
        db_prod.stock_quantity = product.stock_quantity

        session.add(db_prod)
        session.commit()
        session.refresh(db_prod)
        return db_prod

# DELETE Product
@app.delete("/products/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(id: int):
    with Session(engine) as session:
        prod = session.get(Product, id)
        if not prod:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Product with id {id} not found")

        session.delete(prod)
        session.commit()
        return



#Order CRUD Operations

# CREATE Order
@app.post("/orders", response_model=Order, status_code=status.HTTP_201_CREATED)
async def create_order(order: Order):
    with Session(engine) as session:
        # Check foreign key existence
        customer = session.get(Customer, order.customer_id)
        product = session.get(Product, order.product_id)

        if not customer:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Customer ID {order.customer_id} not found.")
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Product ID {order.product_id} not found.")

        session.add(order)
        session.commit()
        session.refresh(order)
        return order

# READ All Orders
@app.get("/orders", response_model=list[Order])
async def read_orders():
    with Session(engine) as session:
        results = session.exec(select(Order)).all()
        return results

# UPDATE Order
@app.put("/orders/{id}", response_model=Order)
async def update_order(id: int, order: Order):
    with Session(engine) as session:
        db_order = session.get(Order, id)
        if not db_order:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Order with id {id} not found")

        db_order.customer_id = order.customer_id
        db_order.product_id = order.product_id
        db_order.quantity = order.quantity

        session.add(db_order)
        session.commit()
        session.refresh(db_order)
        return db_order

# DELETE Order
@app.delete("/orders/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order(id: int):
    with Session(engine) as session:
        order = session.get(Order, id)
        if not order:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Order with id {id} not found")

        session.delete(order)
        session.commit()
        return

@app.get("/Welcome")
async def root():
    return {"message": "E-commerce database commencing.."}

@app.get("/")
async def root():
    return {"message": "loading..."}
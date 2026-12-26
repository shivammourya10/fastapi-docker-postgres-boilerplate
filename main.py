from fastapi import FastAPI
from model import Products

app = FastAPI()


products = [
    Products(id=1, name="AC", description="Room AC", price=1299, quantity=5),
    Products(id=2, name="Laptop", description="Gaming Laptop", price=1499, quantity=10),
    Products(id=3, name="Smartphone", description="5G Smartphone", price=899, quantity=25),
    Products(id=4, name="Refrigerator", description="Double Door Fridge", price=799, quantity=8),
    Products(id=5, name="Washing Machine", description="Front Load Washer", price=599, quantity=12),
    Products(id=6, name="Microwave", description="Convection Microwave", price=199, quantity=15)
]


@app.get("/")
def hello ():
    return "This is first API from FastAPI"

@app.get("/products")
def list_products():
    return products
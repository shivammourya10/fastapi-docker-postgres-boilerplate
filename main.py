from fastapi import FastAPI , Depends
from model import Products
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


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
def list_products(db:Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get(("/product/{id}"))
def get_product_by_id(id:int, db:Session = Depends(get_db)):
    
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product

    return "product not fouond"

@app.post("/product")
def add_product(product:Products):
    
    products.append(product)
    return product

@app.put("/product")
def update_product(id:int,new_product:Products):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = new_product
            return "Product Updated Succefully"
    
    return "Product not found"
    
    
@app.delete("/product")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id==id:
            del products[i]
            return "Product Deleted Success"
    
    return "Product is not found that meant to be Deleted"
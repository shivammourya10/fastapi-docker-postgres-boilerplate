from fastapi import FastAPI , Depends ,HTTPException
from model import Products
from database import session, engine
import database_models
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError 

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


# products = [
#     Products(id=1, name="AC", description="Room AC", price=1299, quantity=5),
#     Products(id=2, name="Laptop", description="Gaming Laptop", price=1499, quantity=10),
#     Products(id=3, name="Smartphone", description="5G Smartphone", price=899, quantity=25),
#     Products(id=4, name="Refrigerator", description="Double Door Fridge", price=799, quantity=8),
#     Products(id=5, name="Washing Machine", description="Front Load Washer", price=599, quantity=12),
#     Products(id=6, name="Microwave", description="Convection Microwave", price=199, quantity=15)
# ]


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
def add_product(product:Products,db:Session = Depends(get_db)):
    db_product = database_models.Product(**product.model_dump())
    
    try:
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product
        
    except IntegrityError:

        db.rollback() 
        raise HTTPException(
            status_code=409, 
            detail=f"Product with ID {product.id} already exists!"
        )

@app.put("/product")
def update_product(id:int,new_product:Products,db:Session = Depends(get_db)):
     db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
     if db_product:
         db_product.name = new_product.name
         db_product.description = new_product.description
         db_product.price = new_product.price
         db_product.quantity = new_product.quantity
         db.commit()
        #  db.refresh(db_product)
        #  return db_product
         return "Product Updated Successfully"
     else:    
        return "Product not found"
    
    
@app.delete("/product")
def delete_product(id:int,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted Success"
    else:
        return "Product is not found that meant to be Deleted"
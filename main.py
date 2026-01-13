from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import products
from database import sess,engine
import databasemodels
from sqlalchemy.orm import Session

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

databasemodels.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome"

product=[
    products(id= 1, name="phone", description="good", price=99, quantity= 10),
    products(id= 2, name="lap", description="good", price=999.9, quantity= 50),
    products(id= 4, name="fridge", description="good", price=10000, quantity= 20)
]

def get_db():
    db=sess()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db=sess()
    count=db.query(databasemodels.products).count
    if count==0:
        for products in product:
         db.add(databasemodels.products(**products.model_dump()))
        db.commit()
init_db()

@app.get("/products")
def get_all_products(db: Session=Depends(get_db)):
    db_product=db.query(databasemodels.products).all()
    return db_product

@app.get("/products/{id}")
def get_products_by_id(id:int, db: Session=Depends(get_db)):
    db_products=db.query(databasemodels.products).filter(databasemodels.products.id == id).first()
    if db_products:
        return db_products
    return "products not found"

@app.post("/products")
def add_products(products:products, db: Session=Depends(get_db)):
    db_products=(databasemodels.products(**products.model_dump()))
    db.add(db_products)
    db.commit()
    return db_products

@app.put("/products/{id}")
def update_products(id:int, products:products, db: Session=Depends(get_db)):
    db_products=db.query(databasemodels.products).filter(databasemodels.products.id == id).first()
    if db_products:
        db_products.id = products.id
        db_products.name = products.name
        db_products.description = products.description
        db_products.price = products.price
        db_products.quantity = products.quantity
        db.commit()
        return "Products Updated"
    else:
        return "Product Not Found"

@app.delete("/products/{id}")
def delete_products(id:int, db: Session=Depends(get_db)):
    db_products=db.query(databasemodels.products).filter(databasemodels.products.id == id).first()
    if db_products:
        db.delete(db_products)
        db.commit()
    else:
        return "Product not found"
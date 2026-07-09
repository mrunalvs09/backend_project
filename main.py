from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import Product, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()


# Database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "FastAPI Backend is Running!"}

@app.put("/products/{product_id}")
def update_product(
    product_id: int,
    product: dict,
    db: Session = Depends(get_db)
):
    existing_product = db.query(Product).filter(Product.id == product_id).first()

    if existing_product:
        existing_product.name = product["name"]
        existing_product.price = product["price"]
        existing_product.category = product["category"]

        db.commit()
        db.refresh(existing_product)

        return existing_product

    return {"message": "Product not found"}
# Get all products
@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    products = db.query(Product).all()
    return products


# Add product
@app.post("/products")
def add_product(product: dict, db: Session = Depends(get_db)):

    new_product = Product(
        id=product["id"],
        name=product["name"],
        price=product["price"],
        category=product["category"]
    )
@app.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()

    if product:
        return product

    return {"message": "Product not found"}
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product
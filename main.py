from fastapi import FastAPI

app = FastAPI()

products = [
    {
        "id": 1,
        "name": "Mobile",
        "price": 20000,
        "category": "Electronics"
    }
]

@app.get("/")
def home():
    return {"message": "FastAPI Backend is Running!"}


# Get all products
@app.get("/products")
def get_products():
    return products


# Get single product
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"message": "Product not found"}


# Add product
@app.post("/products")
def add_product(product: dict):
    products.append(product)
    return {"message": "Product added", "data": product}


# Delete product
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": "Product deleted"}
    return {"message": "Product not found"}
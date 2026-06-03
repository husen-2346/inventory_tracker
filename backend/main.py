from fastapi import FastAPI
from models import ProductDB
from database import SessionLocal



app = FastAPI()

# products = [
#     Product(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
#     Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
#     Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
#     Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
# ]

# @app.get("/")
# def root():
#     return "Home_Page"


# @app.get("/products")
# def get_products():
#     return products

# @app.get("/products/{id}")
# def get_products_by_id(id:int):
#     for product in products:
#         if product.id == id:
#             return product
#     return "product not found"    
        
# #add products
# @app.post("/products")
# def add_product(product:Product):
#     products.append(product)
#     return "product added successfully"

# #update product
# @app.put("/products")
# def update_products(id : int , product : Product):
#     for i in range(len(products)):
#         if products[i].id == id:
#             products[i] = product
#             return "product updated succesfully"
#         else:
#             return "Fail to add product"
        
# #deleting product
# @app.delete("/products")
# def delete_product(id : int):
#     for i in range(len(products)):
#         if products[i].id == id:
#             del products[i]
#             return "product deleted succesfully"
#     return "failed to delete the product"


# Fetching  product from DATABASE 
@app.get("/products")
def fetch_product():
    db = SessionLocal()
    products = db.query(ProductDB).all()
    db.close()
    return products

@app.get("/products/{id}")
def fetch_product_by_ID(id : int):
    db = SessionLocal()
    products = db.query(ProductDB).all()
    for i in range(len(products)):
        if products[i].id == id:
            return products[i]
    return "Product not found"    
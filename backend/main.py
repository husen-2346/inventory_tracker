from fastapi import FastAPI
from models import ProductDB
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal
from schemas import ProductCreate




app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

# --------------------------------
# Fetching  product from DATABASE
# -------------------------------- 
@app.get("/products/")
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

@app.post("/products/")
def add_products(product : ProductCreate):
    db = SessionLocal()
    new_product = ProductDB(
        name=product.name,
        description = product.description,
        price = product.price,
        quantity = product.quantity
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    db.close()

    return new_product


#update operation

@app.put("/products/{product_id}")
def update_products(product_id : int , product : ProductCreate):
    db = SessionLocal()

    db_product = db.query(ProductDB).filter(
        ProductDB.id == product_id
    ).first()

    if not db_product:
        db.close()
        return {"message":"Product not found"}
    
    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity
    
    db.commit()
    db.refresh(db_product)
    db.close()

    return db_product


# delete product
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    db = SessionLocal()

    db_product = db.query(ProductDB).filter(
        ProductDB.id == product_id
    ).first()

    if not db_product:
        db.close()
        return {"message": "Product not found"}
    
    db.delete(db_product)
    db.commit()
    db.close()
    return {"message": "Product deleted successfully"}
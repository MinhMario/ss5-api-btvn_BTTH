from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()
products = [

    {"id": 1, "name": "Keyboard", "price": 500000},

    {"id": 2, "name": "Mouse", "price": 300000}

]
class CreateProduct(BaseModel):
    id:int
    name:str
    price:int
@app.post("/products",status_code=201)
def add_products(product:CreateProduct):
    if not product.name.strip():
        raise HTTPException(status_code=404,detail=f"Ten rong")
    if  product.price<=0:
        raise HTTPException(status_code=404,detail=f"Invalid price")
    products.append({
    "id": len(products) + 1,
    "name": product.name,
    "price": product.price
})
@app.get("/products")
def get_products():
    return products
@app.delete("/products/{product_id}")
def delete_product(product_id:int):
    found=next((p for p in products if p['id']==product_id),None)
    if not found:
        raise HTTPException(status_code=404,detail=f"Khong tim thay san pham")
    products.remove(found)
    
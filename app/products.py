from fastapi import APIRouter
from app.logs import log_request

router = APIRouter()

products = []

@router.post("/products")
def create_product(product: dict):
    products.append(product)
    log_request("/products", 200)
    return product

@router.get("/products")
def get_products():
    log_request("/products", 200)
    return products

from fastapi import APIRouter
from app.logs import log_request

router = APIRouter()

orders = []

@router.post("/orders")
def create_order(order: dict):
    orders.append(order)
    log_request("/orders", 200)
    return order

@router.get("/orders")
def get_orders():
    log_request("/orders", 200)
    return orders


from fastapi import FastAPI
from app.auth import router as auth_router
from app.products import router as products_router
from app.orders import router as orders_router
from app.logs import router as logs_router
from app.ai import router as ai_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(products_router)
app.include_router(orders_router)
app.include_router(logs_router)
app.include_router(ai_router)
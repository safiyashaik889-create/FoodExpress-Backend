from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import connect_database
from app.routes.auth import router as auth_router
from app.routes.food import router as food_router
from app.routes.auth import router as auth_router
from app.routes.food import router as food_router
from app.routes.cart import router as cart_router
from app.routes.order import router as order_router      


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_database()
    yield


app = FastAPI(
    title="FoodExpress API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(auth_router)
app.include_router(food_router)
app.include_router(cart_router)
app.include_router(order_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to FoodExpress API!"
    }
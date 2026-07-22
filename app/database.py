from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.config import MONGODB_URL, DATABASE_NAME
from app.models.user import User
from app.models.food import Food
from app.models.cart import Cart
from app.models.order import Order

client = AsyncIOMotorClient(MONGODB_URL)
database = client[DATABASE_NAME]


async def connect_database():
    await init_beanie(
        database=database,
        document_models=[User, Food, Cart, Order]
    )

    print("✅ MongoDB Connected Successfully!")
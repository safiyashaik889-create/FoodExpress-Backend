from beanie import Document
from pydantic import Field
from datetime import datetime


class Cart(Document):
    user_id: str
    food_id: str
    quantity: int = Field(default=1, gt=0)

    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "cart"
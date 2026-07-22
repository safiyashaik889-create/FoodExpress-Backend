from beanie import Document
from pydantic import Field
from datetime import datetime


class Food(Document):
    name: str = Field(..., min_length=2, max_length=100)
    description: str
    category: str
    price: float
    image_url: str
    is_available: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "foods"
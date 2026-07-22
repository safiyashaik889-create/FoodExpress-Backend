from beanie import Document
from pydantic import Field
from datetime import datetime


class Order(Document):
    user_id: str
    total_amount: float
    status: str = "Pending"

    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "orders"
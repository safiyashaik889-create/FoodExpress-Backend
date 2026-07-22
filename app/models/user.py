from beanie import Document
from pydantic import EmailStr, Field
from datetime import datetime


class User(Document):
    full_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    password: str
    phone: str = Field(..., min_length=10, max_length=15)
    role: str = "user"
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "users"
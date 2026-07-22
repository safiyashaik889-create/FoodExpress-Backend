from pydantic import BaseModel, Field


class FoodCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str
    category: str
    price: float
    image_url: str


class FoodResponse(BaseModel):
    id: str
    name: str
    description: str
    category: str
    price: float
    image_url: str
    is_available: bool
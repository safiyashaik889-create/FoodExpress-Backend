from pydantic import BaseModel, Field


class CartCreate(BaseModel):
    food_id: str
    quantity: int = Field(default=1, gt=0)
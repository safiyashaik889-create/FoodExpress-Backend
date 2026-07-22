from pydantic import BaseModel, Field


class OrderCreate(BaseModel):
    total_amount: float = Field(gt=0)


class OrderUpdate(BaseModel):
    status: str
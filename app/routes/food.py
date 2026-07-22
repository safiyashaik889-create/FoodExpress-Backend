from fastapi import APIRouter, HTTPException

from app.models.food import Food
from app.schemas.food import FoodCreate

router = APIRouter(
    prefix="/foods",
    tags=["Food"]
)


@router.post("/")
async def add_food(food: FoodCreate):

    existing_food = await Food.find_one(Food.name == food.name)

    if existing_food:
        raise HTTPException(
            status_code=400,
            detail="Food item already exists"
        )

    new_food = Food(
        name=food.name,
        description=food.description,
        category=food.category,
        price=food.price,
        image_url=food.image_url
    )

    await new_food.insert()

    return {
        "message": "Food added successfully"
    }


@router.get("/")
async def get_all_foods():

    foods = await Food.find_all().to_list()

    return foods


@router.get("/{food_id}")
async def get_food(food_id: str):

    food = await Food.get(food_id)

    if not food:
        raise HTTPException(
            status_code=404,
            detail="Food not found"
        )

    return food
@router.put("/{food_id}")
async def update_food(food_id: str, food_data: FoodCreate):

    food = await Food.get(food_id)

    if not food:
        raise HTTPException(
            status_code=404,
            detail="Food not found"
        )

    food.name = food_data.name
    food.price = food_data.price
    food.category = food_data.category
    food.description = food_data.description
    food.image_url = food_data.image_url

    await food.save()

    return {
        "message": "Food updated successfully"
    }
@router.delete("/{food_id}")
async def delete_food(food_id: str):

    food = await Food.get(food_id)

    if not food:
        raise HTTPException(
            status_code=404,
            detail="Food not found"
        )

    await food.delete()

    return {
        "message": "Food deleted successfully"
    }
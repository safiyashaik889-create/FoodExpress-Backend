from fastapi import APIRouter, HTTPException

from app.models.cart import Cart
from app.models.food import Food
from app.schemas.cart import CartCreate

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.post("/")
async def add_to_cart(cart: CartCreate):

    # Check whether the food exists
    food = await Food.get(cart.food_id)

    if not food:
        raise HTTPException(
            status_code=404,
            detail="Food not found"
        )

    # Check if the food is already in the cart
    existing_item = await Cart.find_one(
        Cart.food_id == cart.food_id
    )

    if existing_item:
        existing_item.quantity += cart.quantity
        await existing_item.save()

        return {
            "message": "Cart updated successfully"
        }

    # Add a new item to the cart
    new_cart = Cart(
        user_id="demo_user",
        food_id=cart.food_id,
        quantity=cart.quantity
    )

    await new_cart.insert()

    return {
        "message": "Food added to cart successfully"
    }
@router.get("/")
async def view_cart():

    cart_items = await Cart.find_all().to_list()

    return cart_items 
@router.put("/{cart_id}")
async def update_cart(cart_id: str, cart: CartCreate):

    cart_item = await Cart.get(cart_id)

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    # Check whether the new food exists
    food = await Food.get(cart.food_id)

    if not food:
        raise HTTPException(
            status_code=404,
            detail="Food not found"
        )

    cart_item.food_id = cart.food_id
    cart_item.quantity = cart.quantity

    await cart_item.save()

    return {
        "message": "Cart updated successfully"
    }   
@router.delete("/{cart_id}")
async def delete_cart_item(cart_id: str):

    cart_item = await Cart.get(cart_id)

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    await cart_item.delete()

    return {
        "message": "Cart item removed successfully"
    }   
@router.delete("/clear/all")
async def clear_cart():

    cart_items = await Cart.find_all().to_list()

    for item in cart_items:
        await item.delete()

    return {
        "message": "Cart cleared successfully"
    }         
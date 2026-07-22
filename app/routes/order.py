from fastapi import APIRouter, HTTPException

from app.models.order import Order
from app.schemas.order import OrderCreate, OrderUpdate

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post("/")
async def place_order(order: OrderCreate):

    new_order = Order(
        user_id="demo_user",
        total_amount=order.total_amount,
        status="Pending"
    )

    await new_order.insert()

    return {
        "message": "Order placed successfully"
    }
@router.get("/")
async def get_all_orders():

    orders = await Order.find_all().to_list()

    return orders 
@router.get("/{order_id}")
async def get_order(order_id: str):

    order = await Order.get(order_id)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order 
@router.put("/{order_id}")
async def update_order(order_id: str, order_data: OrderUpdate):

    order = await Order.get(order_id)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    order.status = order_data.status

    await order.save()

    return {
        "message": "Order updated successfully"
    }     
@router.put("/{order_id}")
async def update_order(order_id: str, order_data: OrderUpdate):

    order = await Order.get(order_id)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    order.status = order_data.status

    await order.save()

    return {
        "message": "Order status updated successfully"
    } 
@router.delete("/{order_id}")
async def delete_order(order_id: str):

    order = await Order.get(order_id)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    await order.delete()

    return {
        "message": "Order deleted successfully"
    }
        
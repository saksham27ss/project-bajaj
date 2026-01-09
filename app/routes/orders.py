from fastapi import APIRouter, HTTPException
from app.models import OrderRequest
from app.database import orders, trades, portfolio
import uuid

router = APIRouter()

@router.post("/orders")
def place_order(order: OrderRequest):

    if order.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than 0")

    if order.orderType == "LIMIT" and order.price is None:
        raise HTTPException(status_code=400, detail="Price required for LIMIT order")

    order_id = str(uuid.uuid4())

    orders[order_id] = {
        "orderId": order_id,
        "symbol": order.symbol,
        "side": order.side,
        "quantity": order.quantity,
        "status": "EXECUTED"
    }

    # Simulate trade execution
    trades.append({
        "tradeId": str(uuid.uuid4()),
        "symbol": order.symbol,
        "quantity": order.quantity,
        "side": order.side
    })

    # Update portfolio
    if order.side == "BUY":
        portfolio[order.symbol] = portfolio.get(order.symbol, 0) + order.quantity
    else:
        portfolio[order.symbol] = portfolio.get(order.symbol, 0) - order.quantity

    return orders[order_id]

@router.get("/orders/{order_id}")
def get_order(order_id: str):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")
    return orders[order_id]

from fastapi import APIRouter
from app.database import portfolio

router = APIRouter()

@router.get("/portfolio")
def get_portfolio():
    result = []
    for symbol, qty in portfolio.items():
        result.append({
            "symbol": symbol,
            "quantity": qty
        })
    return result

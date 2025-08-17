from pydantic import BaseModel
from typing import Optional, Annotated
from decimal import Decimal
from pydantic import condecimal
from datetime import date

Money = Annotated[Decimal, condecimal(max_digits=10, decimal_places=2)]

class PromotionCreate(BaseModel):
    code: str
    description: Optional[str] = None
    discount_type: str   # "PERCENT" or "FIXED"
    amount: Money
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    min_order_amount: Optional[Money] = None

class PromotionUpdate(BaseModel):
    description: Optional[str] = None
    discount_type: Optional[str] = None
    amount: Optional[Money] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    min_order_amount: Optional[Money] = None

class PromotionOut(PromotionCreate):
    id: int
    class Config: 
        orm_mode = True

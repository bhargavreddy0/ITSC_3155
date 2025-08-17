from datetime import datetime
from typing import List, Optional, Annotated
from decimal import Decimal
from pydantic import BaseModel, condecimal
from .order_item import OrderItemOut  # optional, if you want nested items in responses

Money = Annotated[Decimal, condecimal(max_digits=10, decimal_places=2)]

class OrderItemIn(BaseModel):
    menu_item_id: int
    quantity: int
    unit_price: Money

class OrderCreate(BaseModel):
    customer_id: int
    restaurant_id: int
    address_id: Optional[int] = None
    promo_id: Optional[int] = None
    items: List[OrderItemIn]

class OrderUpdate(BaseModel):
    address_id: Optional[int] = None
    promo_id: Optional[int] = None
    status: Optional[str] = None

class OrderOut(BaseModel):
    id: int
    status: str
    total: Money
    order_date: Optional[datetime] = None
    # If you want to include order items when queried with joins:
    # items: List[OrderItemOut] = []
    class Config:
        orm_mode = True

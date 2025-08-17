from typing import Optional, Annotated
from decimal import Decimal
from pydantic import BaseModel, condecimal

Price = Annotated[Decimal, condecimal(max_digits=10, decimal_places=2)]

class MenuItemCreate(BaseModel):
    restaurant_id: int
    category_id: Optional[int] = None
    name: str
    description: Optional[str] = None
    price: Price
    calories: Optional[int] = None
    is_available: bool = True

class MenuItemUpdate(BaseModel):
    restaurant_id: Optional[int] = None
    category_id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[Price] = None
    calories: Optional[int] = None
    is_available: Optional[bool] = None

class MenuItemOut(MenuItemCreate):
    id: int
    class Config: 
        orm_mode = True

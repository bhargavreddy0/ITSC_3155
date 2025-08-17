from pydantic import BaseModel
from typing import Annotated
from decimal import Decimal
from pydantic import condecimal

Qty = Annotated[Decimal, condecimal(max_digits=12, decimal_places=2)]

class InventoryCreate(BaseModel):
    restaurant_id: int
    ingredient_id: int
    quantity: Qty
    unit: str

class InventoryUpdate(BaseModel):
    restaurant_id: int 
    ingredient_id: int 
    quantity: Qty 
    unit: str 

class InventoryOut(InventoryCreate):
    id: int
    class Config: 
        orm_mode = True

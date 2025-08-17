from pydantic import BaseModel
from typing import Annotated
from decimal import Decimal
from pydantic import condecimal

Amount = Annotated[Decimal, condecimal(max_digits=10, decimal_places=2)]

class MenuItemIngredientCreate(BaseModel):
    menu_item_id: int
    ingredient_id: int
    amount: Amount
    unit: str

class MenuItemIngredientUpdate(BaseModel):
    amount: Amount 
    unit: str 

class MenuItemIngredientOut(MenuItemIngredientCreate):
    
    pass
    class Config:
        orm_mode = True
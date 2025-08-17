from pydantic import BaseModel
from typing import Optional

class RestaurantCreate(BaseModel):
    name: str
    phone: Optional[str] = None
    address_id: Optional[int] = None
    is_open: bool = True

class RestaurantUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    address_id: Optional[int] = None
    is_open: Optional[bool] = None

class RestaurantOut(RestaurantCreate):
    id: int
    class Config: 
        orm_mode = True

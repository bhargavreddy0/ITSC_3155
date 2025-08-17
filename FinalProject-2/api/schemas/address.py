from pydantic import BaseModel
from typing import Optional

class AddressCreate(BaseModel):
    customer_id: int 
    line1: str
    line2: Optional[str] = None
    city: str
    state: str
    zip: str
    country: str = "US"

class AddressUpdate(BaseModel):
    customer_id: int 
    line1: Optional[str] = None
    line2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    zip: Optional[str] = None
    country: Optional[str] = None

class AddressOut(AddressCreate):
    id: int
    class Config: 
        orm_mode = True

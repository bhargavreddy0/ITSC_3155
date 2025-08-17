from pydantic import BaseModel, EmailStr
from typing import Optional, List

class AddressOut(BaseModel):
    id: int
    line1: str
    line2: Optional[str] = None
    city: str
    state: str
    zip: str
    country: str = "US"
    class Config: orm_mode = True

class CustomerBase(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class CustomerOut(CustomerBase):
    id: int
    addresses: List[AddressOut] = []
    class Config: 
        orm_mode = True

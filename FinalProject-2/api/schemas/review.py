from pydantic import BaseModel, conint
from typing import Optional

class ReviewCreate(BaseModel):
    customer_id: int
    restaurant_id: Optional[int] = None
    menu_item_id: Optional[int] = None
    rating: conint(ge=1, le=5)
    comment: Optional[str] = None

class ReviewUpdate(BaseModel):
    rating: conint(ge=1, le=5) 
    comment: Optional[str] = None

class ReviewOut(ReviewCreate):
    id: int
    class Config: 
        orm_mode = True

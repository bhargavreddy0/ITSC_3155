from pydantic import BaseModel

class MenuCategoryCreate(BaseModel):
    restaurant_id: int
    name: str

class MenuCategoryUpdate(BaseModel):
    restaurant_id: int 
    name: str 

class MenuCategoryOut(MenuCategoryCreate):
    id: int
    class Config: 
        orm_mode = True

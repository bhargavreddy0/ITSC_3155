from pydantic import BaseModel

class IngredientCreate(BaseModel):
    name: str
    unit: str

class IngredientUpdate(BaseModel):
    name: str 
    unit: str 

class IngredientOut(IngredientCreate):
    id: int
    class Config: 
        orm_mode = True

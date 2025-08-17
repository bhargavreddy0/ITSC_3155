from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.ingredient import Ingredient
from ..schemas.ingredient import IngredientCreate, IngredientOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/ingredients", tags=["Ingredients"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[IngredientOut])
def list_ingredients(db: Session = Depends(get_db)):
    return db.query(Ingredient).all()

@router.post("/", response_model=IngredientOut, status_code=status.HTTP_201_CREATED)
def create_ingredient(payload: IngredientCreate, db: Session = Depends(get_db)):
    obj = Ingredient(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{ingredient_id}", response_model=IngredientOut)
def read_ingredient(ingredient_id: int, db: Session = Depends(get_db)):
    obj = db.query(Ingredient).get(ingredient_id)
    if not obj: raise HTTPException(404, "Ingredient not found")
    return obj

@router.put("/{ingredient_id}", response_model=IngredientOut)
def update_ingredient(ingredient_id: int, payload: IngredientCreate, db: Session = Depends(get_db)):
    obj = db.query(Ingredient).get(ingredient_id)
    if not obj: raise HTTPException(404, "Ingredient not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{ingredient_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ingredient(ingredient_id: int, db: Session = Depends(get_db)):
    obj = db.query(Ingredient).get(ingredient_id)
    if not obj: raise HTTPException(404, "Ingredient not found")
    db.delete(obj); db.commit()

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.menu_item_ingredient import MenuItemIngredient
from ..schemas.menu_item_ingredient import MenuItemIngredientCreate, MenuItemIngredientOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/menuitem-ingredients", tags=["Menu Item Ingredients"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[MenuItemIngredientOut])
def list_links(db: Session = Depends(get_db)):
    return db.query(MenuItemIngredient).all()

@router.post("/", response_model=MenuItemIngredientOut, status_code=status.HTTP_201_CREATED)
def create_link(payload: MenuItemIngredientCreate, db: Session = Depends(get_db)):
    obj = MenuItemIngredient(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{menu_item_id}/{ingredient_id}", response_model=MenuItemIngredientOut)
def read_link(menu_item_id: int, ingredient_id: int, db: Session = Depends(get_db)):
    obj = db.query(MenuItemIngredient).get((menu_item_id, ingredient_id))
    if not obj: raise HTTPException(404, "Link not found")
    return obj

@router.put("/{menu_item_id}/{ingredient_id}", response_model=MenuItemIngredientOut)
def update_link(menu_item_id: int, ingredient_id: int, payload: MenuItemIngredientCreate, db: Session = Depends(get_db)):
    obj = db.query(MenuItemIngredient).get((menu_item_id, ingredient_id))
    if not obj: raise HTTPException(404, "Link not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{menu_item_id}/{ingredient_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_link(menu_item_id: int, ingredient_id: int, db: Session = Depends(get_db)):
    obj = db.query(MenuItemIngredient).get((menu_item_id, ingredient_id))
    if not obj: raise HTTPException(404, "Link not found")
    db.delete(obj); db.commit()

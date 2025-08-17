from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.menu_category import MenuCategory
from ..schemas.menu_category import MenuCategoryCreate, MenuCategoryOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/menucategories", tags=["Menu Categories"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[MenuCategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return db.query(MenuCategory).all()

@router.post("/", response_model=MenuCategoryOut, status_code=status.HTTP_201_CREATED)
def create_category(payload: MenuCategoryCreate, db: Session = Depends(get_db)):
    obj = MenuCategory(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{category_id}", response_model=MenuCategoryOut)
def read_category(category_id: int, db: Session = Depends(get_db)):
    obj = db.query(MenuCategory).get(category_id)
    if not obj: raise HTTPException(404, "Menu category not found")
    return obj

@router.put("/{category_id}", response_model=MenuCategoryOut)
def update_category(category_id: int, payload: MenuCategoryCreate, db: Session = Depends(get_db)):
    obj = db.query(MenuCategory).get(category_id)
    if not obj: raise HTTPException(404, "Menu category not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    obj = db.query(MenuCategory).get(category_id)
    if not obj: raise HTTPException(404, "Menu category not found")
    db.delete(obj); db.commit()

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.inventory import Inventory
from ..schemas.inventory import InventoryCreate, InventoryOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/inventory", tags=["Inventory"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[InventoryOut])
def list_inventory(db: Session = Depends(get_db)):
    return db.query(Inventory).all()

@router.post("/", response_model=InventoryOut, status_code=status.HTTP_201_CREATED)
def create_inventory(payload: InventoryCreate, db: Session = Depends(get_db)):
    obj = Inventory(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{inventory_id}", response_model=InventoryOut)
def read_inventory(inventory_id: int, db: Session = Depends(get_db)):
    obj = db.query(Inventory).get(inventory_id)
    if not obj: raise HTTPException(404, "Inventory record not found")
    return obj

@router.put("/{inventory_id}", response_model=InventoryOut)
def update_inventory(inventory_id: int, payload: InventoryCreate, db: Session = Depends(get_db)):
    obj = db.query(Inventory).get(inventory_id)
    if not obj: raise HTTPException(404, "Inventory record not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{inventory_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_inventory(inventory_id: int, db: Session = Depends(get_db)):
    obj = db.query(Inventory).get(inventory_id)
    if not obj: raise HTTPException(404, "Inventory record not found")
    db.delete(obj); db.commit()

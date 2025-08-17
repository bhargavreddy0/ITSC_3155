from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.promotion import Promotion
from ..schemas.promotion import PromotionCreate, PromotionOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/promotions", tags=["Promotions"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[PromotionOut])
def list_promotions(db: Session = Depends(get_db)):
    return db.query(Promotion).all()

@router.post("/", response_model=PromotionOut, status_code=status.HTTP_201_CREATED)
def create_promotion(payload: PromotionCreate, db: Session = Depends(get_db)):
    obj = Promotion(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{promo_id}", response_model=PromotionOut)
def read_promotion(promo_id: int, db: Session = Depends(get_db)):
    obj = db.query(Promotion).get(promo_id)
    if not obj: raise HTTPException(404, "Promotion not found")
    return obj

@router.put("/{promo_id}", response_model=PromotionOut)
def update_promotion(promo_id: int, payload: PromotionCreate, db: Session = Depends(get_db)):
    obj = db.query(Promotion).get(promo_id)
    if not obj: raise HTTPException(404, "Promotion not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{promo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_promotion(promo_id: int, db: Session = Depends(get_db)):
    obj = db.query(Promotion).get(promo_id)
    if not obj: raise HTTPException(404, "Promotion not found")
    db.delete(obj); db.commit()

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.review import Review
from ..schemas.review import ReviewCreate, ReviewOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/reviews", tags=["Reviews"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[ReviewOut])
def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()

@router.post("/", response_model=ReviewOut, status_code=status.HTTP_201_CREATED)
def create_review(payload: ReviewCreate, db: Session = Depends(get_db)):
    obj = Review(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{review_id}", response_model=ReviewOut)
def read_review(review_id: int, db: Session = Depends(get_db)):
    obj = db.query(Review).get(review_id)
    if not obj: raise HTTPException(404, "Review not found")
    return obj

@router.put("/{review_id}", response_model=ReviewOut)
def update_review(review_id: int, payload: ReviewCreate, db: Session = Depends(get_db)):
    obj = db.query(Review).get(review_id)
    if not obj: raise HTTPException(404, "Review not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{review_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_review(review_id: int, db: Session = Depends(get_db)):
    obj = db.query(Review).get(review_id)
    if not obj: raise HTTPException(404, "Review not found")
    db.delete(obj); db.commit()

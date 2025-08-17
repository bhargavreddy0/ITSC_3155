from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.restaurant import Restaurant
from ..schemas.restaurant import RestaurantCreate, RestaurantOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/restaurants", tags=["Restaurants"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[RestaurantOut])
def list_restaurants(db: Session = Depends(get_db)):
    return db.query(Restaurant).all()

@router.post("/", response_model=RestaurantOut, status_code=status.HTTP_201_CREATED)
def create_restaurant(payload: RestaurantCreate, db: Session = Depends(get_db)):
    obj = Restaurant(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{restaurant_id}", response_model=RestaurantOut)
def read_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    obj = db.query(Restaurant).get(restaurant_id)
    if not obj: raise HTTPException(404, "Restaurant not found")
    return obj

@router.put("/{restaurant_id}", response_model=RestaurantOut)
def update_restaurant(restaurant_id: int, payload: RestaurantCreate, db: Session = Depends(get_db)):
    obj = db.query(Restaurant).get(restaurant_id)
    if not obj: raise HTTPException(404, "Restaurant not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{restaurant_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    obj = db.query(Restaurant).get(restaurant_id)
    if not obj: raise HTTPException(404, "Restaurant not found")
    db.delete(obj); db.commit()

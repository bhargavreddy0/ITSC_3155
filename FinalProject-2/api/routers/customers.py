from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.customer import Customer
from ..schemas.customer import CustomerCreate, CustomerOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/customers", tags=["Customers"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[CustomerOut])
def list_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()

@router.post("/", response_model=CustomerOut, status_code=status.HTTP_201_CREATED)
def create_customer(payload: CustomerCreate, db: Session = Depends(get_db)):
    obj = Customer(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{customer_id}", response_model=CustomerOut)
def read_customer(customer_id: int, db: Session = Depends(get_db)):
    obj = db.query(Customer).get(customer_id)
    if not obj: raise HTTPException(404, "Customer not found")
    return obj

@router.put("/{customer_id}", response_model=CustomerOut)
def update_customer(customer_id: int, payload: CustomerCreate, db: Session = Depends(get_db)):
    obj = db.query(Customer).get(customer_id)
    if not obj: raise HTTPException(404, "Customer not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    obj = db.query(Customer).get(customer_id)
    if not obj: raise HTTPException(404, "Customer not found")
    db.delete(obj); db.commit()

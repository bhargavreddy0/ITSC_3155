from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.address import Address
from ..schemas.address import AddressCreate, AddressOut
from ..dependencies.database import SessionLocal

router = APIRouter(prefix="/addresses", tags=["Addresses"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[AddressOut])
def list_addresses(db: Session = Depends(get_db)):
    return db.query(Address).all()

@router.post("/", response_model=AddressOut, status_code=status.HTTP_201_CREATED)
def create_address(payload: AddressCreate, db: Session = Depends(get_db)):
    obj = Address(**payload.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{address_id}", response_model=AddressOut)
def read_address(address_id: int, db: Session = Depends(get_db)):
    obj = db.query(Address).get(address_id)
    if not obj: raise HTTPException(404, "Address not found")
    return obj

@router.put("/{address_id}", response_model=AddressOut)
def update_address(address_id: int, payload: AddressCreate, db: Session = Depends(get_db)):
    obj = db.query(Address).get(address_id)
    if not obj: raise HTTPException(404, "Address not found")
    for k, v in payload.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    obj = db.query(Address).get(address_id)
    if not obj: raise HTTPException(404, "Address not found")
    db.delete(obj); db.commit()

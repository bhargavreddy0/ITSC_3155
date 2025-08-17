from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..dependencies.database import SessionLocal
from ..schemas.resource import ResourceCreate, ResourceUpdate, ResourceOut
from . import resources as svc   # <- calls into the service-style functions

router = APIRouter(prefix="/resources", tags=["Resources"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=list[ResourceOut])
def list_resources(db: Session = Depends(get_db)):
    return svc.read_all(db)

@router.post("/", response_model=ResourceOut, status_code=status.HTTP_201_CREATED)
def create_resource(payload: ResourceCreate, db: Session = Depends(get_db)):
    return svc.create(db, payload)

@router.get("/{item_id}", response_model=ResourceOut)
def read_resource(item_id: int, db: Session = Depends(get_db)):
    return svc.read_one(db, item_id)

@router.put("/{item_id}", response_model=ResourceOut)
def update_resource(item_id: int, payload: ResourceUpdate, db: Session = Depends(get_db)):
    return svc.update(db, item_id, payload)

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_resource(item_id: int, db: Session = Depends(get_db)):
    return svc.delete(db, item_id)

from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from sqlalchemy.exc import SQLAlchemyError
from ..models import order_item as model  # model.OrderItem
from ..schemas.order_item import OrderItemOut  # create a simple schema if you haven't


def create(db: Session, request):
    new_item = model.OrderItem(**request.dict(exclude_unset=True))
    try:
        db.add(new_item); db.commit(); db.refresh(new_item)
        return new_item
    except SQLAlchemyError as e:
        db.rollback(); raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))


def read_all(db: Session):
    try:
        return db.query(model.OrderItem).all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))


def read_one(db: Session, item_id: int):
    try:
        item = db.query(model.OrderItem).filter(model.OrderItem.id == item_id).first()
        if not item: raise HTTPException(status_code=404, detail="Id not found!")
        return OrderItemOut.from_orm(item)
    except SQLAlchemyError as e:
        raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))


def update(db: Session, item_id: int, request):
    try:
        q = db.query(model.OrderItem).filter(model.OrderItem.id == item_id)
        if not q.first(): raise HTTPException(status_code=404, detail="Id not found!")
        q.update(request.dict(exclude_unset=True), synchronize_session=False)
        db.commit(); return q.first()
    except SQLAlchemyError as e:
        db.rollback(); raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))


def delete(db: Session, item_id: int):
    try:
        q = db.query(model.OrderItem).filter(model.OrderItem.id == item_id)
        if not q.first(): raise HTTPException(status_code=404, detail="Id not found!")
        q.delete(synchronize_session=False); db.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    except SQLAlchemyError as e:
        db.rollback(); raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))

from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from sqlalchemy.exc import SQLAlchemyError
from ..models import menu_item_ingredient as model  # model.MenuItemIngredient
from ..schemas.menu_item_ingredient import MenuItemIngredientOut


def create(db: Session, request):
    new_item = model.MenuItemIngredient(**request.dict(exclude_unset=True))
    try:
        db.add(new_item); db.commit(); db.refresh(new_item)
        return new_item
    except SQLAlchemyError as e:
        db.rollback(); raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))


def read_all(db: Session):
    try:
        return db.query(model.MenuItemIngredient).all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))


def read_one(db: Session, menu_item_id: int, ingredient_id: int):
    try:
        item = db.query(model.MenuItemIngredient).get((menu_item_id, ingredient_id))
        if not item: raise HTTPException(status_code=404, detail="Composite id not found!")
        return MenuItemIngredientOut.from_orm(item)
    except SQLAlchemyError as e:
        raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))


def update(db: Session, menu_item_id: int, ingredient_id: int, request):
    try:
        q = db.query(model.MenuItemIngredient).filter(
            model.MenuItemIngredient.menu_item_id == menu_item_id,
            model.MenuItemIngredient.ingredient_id == ingredient_id
        )
        if not q.first(): raise HTTPException(status_code=404, detail="Composite id not found!")
        q.update(request.dict(exclude_unset=True), synchronize_session=False)
        db.commit(); return q.first()
    except SQLAlchemyError as e:
        db.rollback(); raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))


def delete(db: Session, menu_item_id: int, ingredient_id: int):
    try:
        q = db.query(model.MenuItemIngredient).filter(
            model.MenuItemIngredient.menu_item_id == menu_item_id,
            model.MenuItemIngredient.ingredient_id == ingredient_id
        )
        if not q.first(): raise HTTPException(status_code=404, detail="Composite id not found!")
        q.delete(synchronize_session=False); db.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    except SQLAlchemyError as e:
        db.rollback(); raise HTTPException(status_code=400, detail=str(getattr(e, "orig", e)))

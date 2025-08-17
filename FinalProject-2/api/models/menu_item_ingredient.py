
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, ForeignKey, Numeric, String, UniqueConstraint

Base = declarative_base()

class MenuItemIngredient(Base):
    __tablename__ = "menu_item_ingredients"
    menu_item_id = Column(Integer, ForeignKey("menu_items.id", ondelete="CASCADE"), primary_key=True)
    ingredient_id = Column(Integer, ForeignKey("ingredients.id", ondelete="CASCADE"), primary_key=True)
    amount = Column(Numeric(10,2), nullable=False)
    unit = Column(String(20), nullable=False)


from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, ForeignKey, Numeric, String

Base = declarative_base()

class Inventory(Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id", ondelete="CASCADE"), nullable=False)
    ingredient_id = Column(Integer, ForeignKey("ingredients.id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Numeric(12,2), nullable=False, default=0)
    unit = Column(String(20), nullable=False)

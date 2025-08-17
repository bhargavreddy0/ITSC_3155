from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, Numeric

from .restaurant import Restaurant

Base = declarative_base()

class MenuItem(Base):
    __tablename__ = "menu_items"
    id = Column(Integer, primary_key=True)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id", ondelete="CASCADE"), nullable=False)
    category_id = Column(Integer, ForeignKey("menu_categories.id", ondelete="SET NULL"))
    name = Column(String(120), nullable=False)
    description = Column(Text)
    price = Column(Numeric(10,2), nullable=False)
    calories = Column(Integer)
    is_available = Column(Boolean, nullable=False, default=True)

    restaurant = relationship("Restaurant", back_populates="menu_items")
    category = relationship("MenuCategory", back_populates="items")
    order_items = relationship("OrderItem", back_populates="menu_item")


from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Numeric, func

Base = declarative_base()

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id"), nullable=False)
    address_id = Column(Integer, ForeignKey("addresses.id"))
    promo_id = Column(Integer, ForeignKey("promotions.id"))
    order_date = Column(DateTime, server_default=func.now(), nullable=False)
    tracking_number = Column(String(40))
    status = Column(String(20), nullable=False, default="PENDING")
    subtotal = Column(Numeric(10,2), nullable=False, default=0)
    discount = Column(Numeric(10,2), nullable=False, default=0)
    total = Column(Numeric(10,2), nullable=False, default=0)

    customer = relationship("Customer", back_populates="orders")
    restaurant = relationship("Restaurant", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
    payment = relationship("Payment", back_populates="order", uselist=False, cascade="all, delete-orphan")

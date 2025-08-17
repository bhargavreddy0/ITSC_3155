
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, ForeignKey, DateTime, func

Base = declarative_base()

class CustomerPromotion(Base):
    __tablename__ = "customers_promotions"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id", ondelete="CASCADE"), nullable=False)
    promotion_id = Column(Integer, ForeignKey("promotions.id", ondelete="CASCADE"), nullable=False)
    used_at = Column(DateTime, server_default=func.now())

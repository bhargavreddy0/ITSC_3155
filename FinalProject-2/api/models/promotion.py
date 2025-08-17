
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Text, Numeric, Date, CheckConstraint, UniqueConstraint

Base = declarative_base()

class Promotion(Base):
    __tablename__ = "promotions"
    id = Column(Integer, primary_key=True)
    code = Column(String(40), nullable=False, unique=True, index=True)
    description = Column(Text)
    discount_type = Column(String(10), nullable=False)  # PERCENT or FIXED
    amount = Column(Numeric(10,2), nullable=False)
    start_date = Column(Date)
    end_date = Column(Date)
    min_order_amount = Column(Numeric(10,2), default=0)

    __table_args__ = (
        CheckConstraint("discount_type in ('PERCENT','FIXED')", name='ck_discount_type'),
    )

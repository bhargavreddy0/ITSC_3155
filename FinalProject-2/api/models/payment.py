
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, DateTime, func, UniqueConstraint

Base = declarative_base()

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("orders.id", ondelete="CASCADE"), nullable=False, unique=True)
    payment_type = Column(String(20), nullable=False)         # CARD, CASH
    transaction_status = Column(String(20), nullable=False)   # SUCCESS, FAILED, PENDING
    provider = Column(String(40))                              # Stripe, PayPal
    card_last4 = Column(String(4))
    amount = Column(Numeric(10,2), nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    order = relationship("Order", back_populates="payment")

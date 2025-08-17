from pydantic import BaseModel
from typing import Optional, Annotated
from decimal import Decimal
from pydantic import condecimal

Money = Annotated[Decimal, condecimal(max_digits=10, decimal_places=2)]

class PaymentCreate(BaseModel):
    order_id: int
    payment_type: str           # CARD, CASH
    transaction_status: str     # SUCCESS, FAILED, PENDING
    provider: Optional[str] = None
    card_last4: Optional[str] = None
    amount: Money

class PaymentUpdate(BaseModel):
    payment_type: Optional[str] = None
    transaction_status: Optional[str] = None
    provider: Optional[str] = None
    card_last4: Optional[str] = None
    amount: Optional[Money] = None

class PaymentOut(PaymentCreate):
    id: int
    class Config: 
        orm_mode = True

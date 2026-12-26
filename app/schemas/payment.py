from pydantic import BaseModel
from typing import Optional


class PaymentMethod(BaseModel):
    method_type: str
    provider: Optional[str] = None
    card_type: Optional[str] = None
    is_default: bool = False
from pydantic import BaseModel, Field
from typing import List, Optional


class BankCard(BaseModel):
    bank_name: str
    card_type: str
    card_network: Optional[str] = None


class UserProfile(BaseModel):
    user_id: str
    location: str

    memberships: List[str] = Field(default_factory=list)
    bank_cards: List[BankCard] = Field(default_factory=list)

    preferred_payment_methods: List[str] = Field(default_factory=list)
    preferred_delivery_time: Optional[str] = None
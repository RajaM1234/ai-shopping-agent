from pydantic import BaseModel, Field
from typing import Literal


class Offer(BaseModel):

    offer_id: str

    listing_id: str

    marketplace: str

    title: str

    description: str | None = None

    offer_type: Literal[
        "product_discount",
        "bank_offer",
        "coupon",
        "cashback",
        "membership",
        "emi",
        "exchange",
        "bundle"
    ]

    discount_type: Literal[
        "flat",
        "percentage",
        "cashback",
        "benefit"
    ]

    discount_value: float = Field(ge=0)

    minimum_purchase: float | None = Field(default=None, ge=0)

    maximum_discount: float | None = Field(default=None, ge=0)

    bank_name: str | None = None

    card_type: str | None = None

    membership_required: str | None = None

    coupon_code: str | None = None

    terms_and_conditions: list[str] = Field(default_factory=list)

    verified: bool = False
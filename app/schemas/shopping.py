from pydantic import BaseModel, Field
from typing import Literal


class ShoppingRequest(BaseModel):
    query: str = Field(min_length=3)

    budget: float | None = Field(default=None, gt=0)
    currency: str = "INR"

    preferred_brands: list[str] = Field(default_factory=list)

    expected_delivery_days: int | None = Field(default=None, gt=0)

    use_case: str | None = None
    for_whom: str | None = None

    priority: Literal[
        "price",
        "quality",
        "performance",
        "convenience",
        "balanced"
    ] = "balanced"

    minimum_rating: float | None = Field(
        default=None, ge=0, le=5
    )

    condition: Literal[
        "new",
        "refurbished",
        "either"
    ] = "new"
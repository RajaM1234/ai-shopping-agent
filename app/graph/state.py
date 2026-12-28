from typing import TypedDict, Any
from app.schemas.shopping import ShoppingRequest


class ShoppingState(TypedDict):
    request: ShoppingRequest
    intent: dict[str, Any]
    products: list[dict[str, Any]]
    listings: list[dict[str, Any]]
    comparisons: list[dict[str, Any]]
    recommendations: list[dict[str, Any]]
    error: str | None
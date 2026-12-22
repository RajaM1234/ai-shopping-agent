from pydantic import BaseModel, Field


class Product(BaseModel):
    product_id: str
    name: str
    brand: str
    category: str
    description: str | None = None
    specifications: dict[str, str] = Field(default_factory=dict)


class ProductListing(BaseModel):
    listing_id: str
    product_id: str
    marketplace: str
    price: float = Field(gt=0)
    currency: str = "INR"
    product_url: str
    availability: bool = True
    delivery_days: int | None = None
    rating: float | None = Field(default=None, ge=0, le=5)
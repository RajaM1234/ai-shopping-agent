from pydantic import BaseModel, Field


class Product(BaseModel):
    product_id: str
    name: str
    brand: str
    category: str
    description: str | None = None
    image_url: str | None = None
    specifications: dict[str, str] = Field(default_factory=dict)


class ProductListing(BaseModel):
    listing_id: str
    product_id: str
    marketplace: str
    price: float = Field(gt=0)
    mrp: float | None = None
    currency: str = "INR"
    product_url: str
    availability: bool | None = None
    stock_status: str = "unknown"
    delivery_days: int | None = None
    shipping_charge: float | None = None
    offers: list[str] = Field(default_factory=list)
    rating: float | None = Field(default=None, ge=0, le=5)
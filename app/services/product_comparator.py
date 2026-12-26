from app.schemas.product import Product, ProductListing


def compare_products(
    product: Product,
    listings: list[ProductListing]
):
    if len(listings) < 2:
        raise ValueError("At least two listings are required")

    comparison = []

    for listing in listings:
        comparison.append({
            "product_name": product.name,
            "brand": product.brand,
            "marketplace": listing.marketplace,
            "price": listing.price,
            "currency": listing.currency,
            "availability": listing.availability,
            "delivery_days": listing.delivery_days,
            "rating": listing.rating,
            "specifications": product.specifications
        })

    comparison.sort(key=lambda x: x["price"])

    return {
        "product_name": product.name,
        "listings_compared": len(comparison),
        "comparison": comparison,
        "lowest_price": comparison[0]
    }

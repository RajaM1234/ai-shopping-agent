from app.schemas.shopping import ShoppingRequest
from app.schemas.product import Product, ProductListing


def rank_products(
    products: list[Product],
    listings: list[ProductListing],
    request: ShoppingRequest
):
    ranked_products = []

    for product in products:
        product_listings = [
            listing for listing in listings
            if listing.product_id == product.product_id
            and listing.availability
            and listing.currency == request.currency
        ]

        for listing in product_listings:
            score = 0

            # Budget scoring
            if request.budget:
                if listing.price <= request.budget:
                    score += 25
                else:
                    score += max(
                        0,
                        25 - ((listing.price - request.budget)
                              / request.budget * 25)
                    )

            # Brand preference
            if request.preferred_brands:
                if product.brand.lower() in [
                    brand.lower() for brand in request.preferred_brands
                ]:
                    score += 20

            # Delivery scoring
            if request.expected_delivery_days:
                if listing.delivery_days is not None:
                    if listing.delivery_days <= request.expected_delivery_days:
                        score += 15

            # Rating scoring
            if listing.rating is not None:
                if (
                    request.minimum_rating is None
                    or listing.rating >= request.minimum_rating
                ):
                    score += (listing.rating / 5) * 20

            # Query relevance
            search_text = (
                product.name + " " +
                product.brand + " " +
                product.category + " " +
                product.description if product.description
                else product.name + " " + product.brand + " " + product.category
            ).lower()

            keywords = request.query.lower().split()

            matched_keywords = sum(
                1 for keyword in keywords if keyword in search_text
            )

            if keywords:
                score += (matched_keywords / len(keywords)) * 20

            ranked_products.append({
                "product": product,
                "listing": listing,
                "score": round(score, 2)
            })

    ranked_products.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return ranked_products
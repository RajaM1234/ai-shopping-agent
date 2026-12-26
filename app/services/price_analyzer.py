from app.schemas.product import ProductListing


def analyze_prices(listings: list[ProductListing]):

    if not listings:
        raise ValueError("No product listings provided")

    prices = [listing.price for listing in listings]

    lowest_price = min(prices)
    highest_price = max(prices)
    average_price = sum(prices) / len(prices)

    return {
        "lowest_price": round(lowest_price, 2),
        "highest_price": round(highest_price, 2),
        "average_price": round(average_price, 2),
        "price_difference": round(highest_price - lowest_price, 2),
        "potential_savings": round(highest_price - lowest_price, 2),
        "price_competitiveness": (
            "Competitive"
            if lowest_price <= average_price
            else "Expensive"
        )
    }
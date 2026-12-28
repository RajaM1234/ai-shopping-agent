
from app.schemas.shopping import ShoppingRequest
from app.schemas.product import Product, ProductListing
from app.services.product_ranker import rank_products


def test_rank_products():
    products = [
        Product(
            product_id="P1",
            name="ASUS Vivobook",
            brand="ASUS",
            category="Laptop",
            description="Laptop for programming"
        ),
        Product(
            product_id="P2",
            name="Lenovo IdeaPad",
            brand="Lenovo",
            category="Laptop",
            description="Laptop for everyday use"
        )
    ]

    listings = [
        ProductListing(
            listing_id="L1",
            product_id="P1",
            marketplace="Amazon",
            price=65000,
            currency="INR",
            product_url="https://example.com/asus",
            availability=True,
            delivery_days=3,
            rating=4.5
        ),
        ProductListing(
            listing_id="L2",
            product_id="P2",
            marketplace="Flipkart",
            price=55000,
            currency="INR",
            product_url="https://example.com/lenovo",
            availability=True,
            delivery_days=5,
            rating=4.2
        )
    ]

    request = ShoppingRequest(
        query="Laptop for programming",
        budget=70000,
        currency="INR",
        preferred_brands=["ASUS"],
        expected_delivery_days=4,
        priority="balanced",
        minimum_rating=4.0
    )

    result = rank_products(products, listings, request)

    assert len(result) == 2
    assert result[0]["product"].brand == "ASUS"
    assert result[0]["score"] > result[1]["score"]


def test_unavailable_products_are_excluded():
    products = [
        Product(
            product_id="P1",
            name="ASUS Vivobook",
            brand="ASUS",
            category="Laptop"
        )
    ]

    listings = [
        ProductListing(
            listing_id="L1",
            product_id="P1",
            marketplace="Amazon",
            price=65000,
            currency="INR",
            product_url="https://example.com/asus",
            availability=False
        )
    ]

    request = ShoppingRequest(
        query="ASUS Laptop",
        budget=70000
    )

    result = rank_products(products, listings, request)

    assert len(result) == 0
from app.schemas.shopping import ShoppingRequest
from app.agents.intent import understand_intent


def test_understand_intent():
    request = ShoppingRequest(
        query="I need a laptop for programming and gaming",
        budget=75000,
        currency="INR",
        preferred_brands=["ASUS", "Lenovo"],
        priority="performance"
    )

    result = understand_intent(request)

    assert result.product_category
    assert result.product_type
    assert isinstance(result.key_requirements, list)
    assert isinstance(result.search_keywords, list)
    assert isinstance(result.clarification_needed, bool)
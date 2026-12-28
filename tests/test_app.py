from app.schemas.shopping import ShoppingRequest
from app.agents.intent import understand_intent

request = ShoppingRequest(
    query="Laptop for programming and gaming",
    budget=75000,
    currency="INR",
    preferred_brands=["ASUS", "Lenovo"],
    priority="performance"
)

result = understand_intent(request)

print(result.model_dump_json(indent=4))
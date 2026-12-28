from app.schemas.shopping import ShoppingRequest
from app.graph.workflow import shopping_graph

request = ShoppingRequest(
    query="Laptop for programming and gaming",
    budget=75000,
    currency="INR",
    preferred_brands=["ASUS", "Lenovo"],
    priority="performance"
)

initial_state = {
    "request": request,
    "intent": {},
    "products": [],
    "comparisons": [],
    "recommendations": [],
    "error": None
}

result = shopping_graph.invoke(initial_state)

print(result["intent"])
from app.agents.intent import understand_intent
from app.graph.state import ShoppingState


def requirement_analyzer_node(state: ShoppingState):

    request = state["request"]

    intent = understand_intent(request)

    return {
        "intent": intent.model_dump(),
        "error": None
    }
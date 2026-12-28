from langgraph.graph import StateGraph, START, END

from app.graph.state import ShoppingState
from app.agents.intent import understand_intent


def intent_node(state: ShoppingState):

    result = understand_intent(state["request"])

    return {
        "intent": result.model_dump(),
        "error": None
    }


def clarification_node(state: ShoppingState):

    questions = state["intent"]["clarification_questions"]

    return {
        "error": "Clarification required: " + " ".join(questions)
    }


def route_after_intent(state: ShoppingState):

    if state["intent"]["clarification_needed"]:
        return "clarification"

    return "end"


graph = StateGraph(ShoppingState)

graph.add_node("understand_intent", intent_node)
graph.add_node("clarification", clarification_node)

graph.add_edge(START, "understand_intent")

graph.add_conditional_edges(
    "understand_intent",
    route_after_intent,
    {
        "clarification": "clarification",
        "end": END
    }
)

graph.add_edge("clarification", END)

shopping_graph = graph.compile()
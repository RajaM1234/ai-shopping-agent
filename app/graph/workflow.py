from langgraph.graph import StateGraph, START, END

from app.graph.state import ShoppingState
from app.agents.intent import understand_intent


def intent_node(state: ShoppingState):

    result = understand_intent(state["request"])

    return {
        "intent": result.model_dump()
    }


graph = StateGraph(ShoppingState)

graph.add_node("understand_intent", intent_node)

graph.add_edge(START, "understand_intent")
graph.add_edge("understand_intent", END)

shopping_graph = graph.compile()

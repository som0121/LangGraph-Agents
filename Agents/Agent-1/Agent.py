from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):

    message: str

def greeting_node(state: AgentState) -> AgentState:

    """ Simple node that adds a greeting message to the state"""

    return {"message": f"Hey {state['message']}, how is your day going?"}

graph = StateGraph(AgentState)

graph.add_node("greeter", greeting_node)

graph.add_edge(START, "greeter")
graph.add_edge("greeter", END)

app = graph.compile()

result = app.invoke({"message": "Som"})

print(result["message"])

from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):

    values: List[int]
    name: str
    result: str

def process_values(state: AgentState) -> AgentState:
    """This function handles multiple different inputs"""

    print(state)

    result = f"Hi there {state['name']}! Your sum = {sum(state['values'])}"

    return {"result": result}

graph = StateGraph(AgentState)

graph.add_node("processor", process_values)

graph.add_edge(START, "processor")  # Set the starting node
graph.add_edge("processor", END)    # Set the ending point

app = graph.compile()  # Compiling the graph

# Save a picture of the graph. Rendering the PNG uses the mermaid.ink web
# service, so fall back to printing the Mermaid text when offline.
try:
    with open("graph.png", "wb") as f:
        f.write(app.get_graph().draw_mermaid_png())
    print("Graph image saved to graph.png")
    
except Exception as e:
    print(f"Could not render graph image ({e}). Mermaid text:")
    print(app.get_graph().draw_mermaid())

answers = app.invoke({"values": [1, 2, 3, 4], "name": "Som"})

print(answers)
print(answers["result"])

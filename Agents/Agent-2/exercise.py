from math import prod
from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):

    values: List[int]
    name: str
    operation: str
    result: str

def calculate(state: AgentState) -> AgentState:
    """Adds or multiplies the values, depending on the operation"""

    values = state["values"]
    operation = state["operation"]

    if operation == "+":
        answer = sum(values)
    elif operation == "*":
        answer = prod(values)
    else:
        return {"result": f"Sorry {state['name']}, '{operation}' is not a supported operation. Use '+' or '*'."}

    return {"result": f"Hi {state['name']}, your answer is: {answer}"}

graph = StateGraph(AgentState)

graph.add_node("calculator", calculate)

graph.add_edge(START, "calculator")
graph.add_edge("calculator", END)

app = graph.compile()

answers = app.invoke({"values": [1, 2, 3, 4], "name": "Som", "operation": "+"})
print(answers["result"])

answers = app.invoke({"values": [1, 2, 3, 4], "name": "Som", "operation": "*"})
print(answers["result"])

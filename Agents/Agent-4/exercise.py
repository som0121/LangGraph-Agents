from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):

    number1: int
    operation: str
    number2: int
    number3: int
    number4: int
    operation2: str
    finalNumber: int
    finalNumber2: int

def adder(state: AgentState) -> AgentState:
    """This node adds number1 and number2"""

    return {"finalNumber": state["number1"] + state["number2"]}

def subtractor(state: AgentState) -> AgentState:
    """This node subtracts number2 from number1"""

    return {"finalNumber": state["number1"] - state["number2"]}

def adder2(state: AgentState) -> AgentState:
    """This node adds number3 and number4"""

    return {"finalNumber2": state["number3"] + state["number4"]}

def subtractor2(state: AgentState) -> AgentState:
    """This node subtracts number4 from number3"""

    return {"finalNumber2": state["number3"] - state["number4"]}

def decide_next_node(state: AgentState) -> str:
    """This function selects the edge to follow after the first router"""

    if state["operation"] == "+":
        return "addition_operation"

    elif state["operation"] == "-":
        return "subtraction_operation"

    else:
        raise ValueError(f"Unsupported operation: {state['operation']}")

def decide_next_node2(state: AgentState) -> str:
    """This function selects the edge to follow after the second router"""

    if state["operation2"] == "+":
        return "addition_operation2"

    elif state["operation2"] == "-":
        return "subtraction_operation2"

    else:
        raise ValueError(f"Unsupported operation2: {state['operation2']}")


graph = StateGraph(AgentState)

graph.add_node("router", lambda state: state)
graph.add_node("add_node", adder)
graph.add_node("subtract_node", subtractor)
graph.add_node("router2", lambda state: state)
graph.add_node("add_node2", adder2)
graph.add_node("subtract_node2", subtractor2)

graph.add_edge(START, "router")

graph.add_conditional_edges(
    "router",
    decide_next_node,
    {
        # Edge : Node
        "addition_operation": "add_node",
        "subtraction_operation": "subtract_node",
    },
)

graph.add_edge("add_node", "router2")
graph.add_edge("subtract_node", "router2")

graph.add_conditional_edges(
    "router2",
    decide_next_node2,
    {
        # Edge : Node
        "addition_operation2": "add_node2",
        "subtraction_operation2": "subtract_node2",
    },
)

graph.add_edge("add_node2", END)
graph.add_edge("subtract_node2", END)

app = graph.compile()

initial_state = AgentState(
    number1=10,
    operation="-",
    number2=5,
    number3=7,
    number4=2,
    operation2="+",
    finalNumber=0,
    finalNumber2=0,
)

result = app.invoke(initial_state)

print(result)
print(f"finalNumber = {result['finalNumber']}, finalNumber2 = {result['finalNumber2']}")

from langgraph.graph import StateGraph, START, END
import random
from typing import TypedDict, List

MAX_GUESSES = 7

class AgentState(TypedDict):

    player_name: str
    target_number: int
    guesses: List[int]
    attempts: int
    lower_bound: int
    upper_bound: int
    hint: str

def setup_node(state: AgentState) -> AgentState:
    """Greets the player and picks the secret number within the bounds"""

    print(f"Welcome, {state['player_name']}! The number is between {state['lower_bound']} and {state['upper_bound']}.")

    return {
        "target_number": random.randint(state["lower_bound"], state["upper_bound"]),
        "guesses": [],
        "attempts": 0,
        "hint": "",
    }

def guess_node(state: AgentState) -> AgentState:
    """Guesses the middle of the remaining range"""

    guess = (state["lower_bound"] + state["upper_bound"]) // 2
    attempts = state["attempts"] + 1

    print(f"Attempt {attempts}: guessing {guess} (range {state['lower_bound']}-{state['upper_bound']})")

    return {"guesses": state["guesses"] + [guess], "attempts": attempts}

def hint_node(state: AgentState) -> AgentState:
    """Says higher or lower and narrows the bounds to match"""

    guess = state["guesses"][-1]

    if guess < state["target_number"]:
        print("Hint: higher")
        return {"hint": "higher", "lower_bound": guess + 1}

    elif guess > state["target_number"]:
        print("Hint: lower")
        return {"hint": "lower", "upper_bound": guess - 1}

    else:
        print(f"Correct! Found {guess} in {state['attempts']} attempts.")
        return {"hint": "correct"}

def should_continue(state: AgentState) -> str:
    """Stops on a correct guess or when the guesses run out"""

    if state["hint"] == "correct":
        return "exit"

    elif state["attempts"] >= MAX_GUESSES:
        print(f"Out of guesses! The number was {state['target_number']}.")
        return "exit"

    else:
        return "continue"


graph = StateGraph(AgentState)

graph.add_node("setup", setup_node)
graph.add_node("guess", guess_node)
graph.add_node("hint_node", hint_node)  # "hint" is already a state key, so it can't be a node name

graph.add_edge(START, "setup")
graph.add_edge("setup", "guess")
graph.add_edge("guess", "hint_node")

graph.add_conditional_edges(
    "hint_node",
    should_continue,
    {
        # Edge : Node
        "continue": "guess",  # loop back for another guess
        "exit": END,
    },
)

app = graph.compile()

result = app.invoke({"player_name": "Som", "guesses": [], "attempts": 0, "lower_bound": 1, "upper_bound": 20})
print(result)

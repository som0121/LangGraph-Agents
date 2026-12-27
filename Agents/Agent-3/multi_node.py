from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):

    name: str
    age: int
    skills: List[str]
    result: str

def personalize_name(state: AgentState) -> AgentState:
    """First node: greets the user by name"""

    return {"result": f"{state['name']}, welcome to the system!"}

def describe_age(state: AgentState) -> AgentState:
    """Second node: adds the user's age to the message"""

    return {"result": f"{state['result']} You are {state['age']} years old!"}

def list_skills(state: AgentState) -> AgentState:
    """Third node: adds the user's skills as a formatted string"""

    skills = state["skills"]

    if not skills:
        return {"result": f"{state['result']} You have not listed any skills yet."}

    if len(skills) == 1:
        formatted = skills[0]
    else:
        formatted = f"{', '.join(skills[:-1])} and {skills[-1]}"

    return {"result": f"{state['result']} You have skills in: {formatted}."}

graph = StateGraph(AgentState)

graph.add_node("personalize_name", personalize_name)
graph.add_node("describe_age", describe_age)
graph.add_node("list_skills", list_skills)

graph.add_edge(START, "personalize_name")
graph.add_edge("personalize_name", "describe_age")
graph.add_edge("describe_age", "list_skills")
graph.add_edge("list_skills", END)

app = graph.compile()

answers = app.invoke({"name": "Som", "age": 23, "skills": ["Python", "Gen Ai", "Fastapi"]})

print(answers["result"])

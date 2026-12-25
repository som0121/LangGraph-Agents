# LangGraph-Agents

A collection of small agents built with [LangGraph](https://github.com/langchain-ai/langgraph), each one showing a basic graph-building concept.

## Project structure

```
LangGraph-Agents/
└── Agents/
    ├── Agent-1/
    │   ├── Agent.py              # Single-node greeting graph
    │   └── requirements.txt      # langgraph==1.3.6
    ├── Agent-2/
    │   ├── multi_input.py        # Graph with multiple state inputs
    │   ├── exercise.py           # Add or multiply a list of values
    │   └── graph.png             # Rendered diagram of the multi_input graph
    └── Agent-3/
        └── Sequential_Agent.py   # Two nodes run one after the other
```

## Agents

### Agent-1: Greeting agent

`Agents/Agent-1/Agent.py`

A one-node graph. The state holds a single `message`; the `greeter` node turns a name into a greeting.

- Input: `{"message": "Som"}`
- Output: `Hey Som, how is your day going?`

### Agent-2: Multiple inputs

`Agents/Agent-2/multi_input.py`

A one-node graph whose state has several fields (`values`, `name`, `result`). The `processor` node sums the list of values and writes a message to `result`. The script also saves a picture of the graph to `graph.png` (rendered through the mermaid.ink web service) and prints the Mermaid text instead if it cannot render the image.

- Input: `{"values": [1, 2, 3, 4], "name": "Som"}`
- Output: `Hi there Som! Your sum = 10`

`Agents/Agent-2/exercise.py`

An exercise on the same idea: the `calculator` node adds (`+`) or multiplies (`*`) the values depending on the `operation` field, and returns a friendly message for any other operation.

- `operation: "+"` → `Hi Som, your answer is: 10`
- `operation: "*"` → `Hi Som, your answer is: 24`

### Agent-3: Sequential agent

`Agents/Agent-3/Sequential_Agent.py`

A graph with two nodes connected in sequence: `first_node` → `second_node`. The first node builds a greeting from `name`, and the second appends the `age` to it, so the final message is built up across the nodes.

- Input: `{"name": "Som", "age": "23"}`
- Output: the state with `final` set to the combined greeting and age message

## Running an agent

From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r Agents/Agent-1/requirements.txt
```

Then run any agent from its own folder, for example:

```powershell
cd Agents/Agent-3
python Sequential_Agent.py
```

> `Sequential_Agent.py` uses nested double quotes inside f-strings, which needs Python 3.12 or later.

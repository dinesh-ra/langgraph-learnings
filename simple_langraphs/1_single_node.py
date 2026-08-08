from typing import TypedDict
from langgraph.graph import StateGraph, START, END 

# Initialize the data component of the state graph
class State(TypedDict):
    data: str
    counter: int

# Initialize the state_graph
graph_builder = StateGraph(State)

def process_state(state: State):
    print("Current state data: ", state['data'],
          "Counter: ", state['counter'])

    return {
        "data": state['data'].upper(),
        "counter": state['counter'] + 1
    }

# Define nodes in the state graph
graph_builder.add_node('process_state', process_state)

# Define the edges in the state graph
graph_builder.add_edge(START, 'process_state')
graph_builder.add_edge('process_state', END)

# Compile the graph
graph = graph_builder.compile()
graph.get_graph().draw_mermaid_png(output_file_path="images/1_single_node.png")

initial_state = {
    "data": "Hello from langgraph-learnings!",
    "counter": 0
}

result = graph.invoke(initial_state)

print("Final state data: ", result['data'],
      "Counter: ", result['counter'])
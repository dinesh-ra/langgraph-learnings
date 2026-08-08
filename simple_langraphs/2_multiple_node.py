from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# Initialize the data component of the state graph

class State(TypedDict):
    messages: str

# Initialize the state_graph
graph_builder = StateGraph(State)

def node_1(state: State):
    print("Node 1 recieves: ", state['messages'])

    return {
        "messages": "Node 1 completed"
    }

def node_2(state: State):
    print("Node 2 recieves: ", state['messages'])

    return {
        "messages": "Node 2 completed"
    }

def node_3(state: State):
    print("Node 3 recieves: ", state['messages'])

    return {
        "messages": "Node 3 completed"
    }

# Define the nodes in the state graph
graph_builder.add_node('node_1', node_1)
graph_builder.add_node('node_2', node_2)
graph_builder.add_node('node_3', node_3)

# Define the edges in the state graph
graph_builder.add_edge(START, 'node_1')
graph_builder.add_edge('node_1', 'node_2')
graph_builder.add_edge('node_2', 'node_3')
graph_builder.add_edge('node_3', END)

# Compile the graph
graph = graph_builder.compile()

graph.get_graph().draw_mermaid_png(output_file_path="images/2_multiple_node.png")

result = graph.invoke(
    {
        "messages": "Hello from langgraph-learnings!"
    }
)

print("Final state messages: ", result['messages'])
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END, add_messages

# Initialize the data component of the state graph
class State(TypedDict):
    messages: Annotated[list, add_messages]

graph_builder = StateGraph(State)

def node_1(state: State):
    print("Invoked Node 1")
    return {
        "messages": "Node 1 execution finished"
    }

def node_2(state: State):
    print("Inside Node 2")
    return {
        "messages": "Node 2 execution completed"
    }

def node_3(state: State):
    print("Inside final state")
    return {
        "messages": "We are done here"
    }

# Add nodes to the graph
graph_builder.add_node('node_1', node_1)
graph_builder.add_node('node_2', node_2)
graph_builder.add_node('node_3', node_3)

# Add edges to the graph
graph_builder.add_edge(START, 'node_1')
graph_builder.add_edge('node_1', 'node_2')
graph_builder.add_edge('node_2', 'node_3')
graph_builder.add_edge('node_3', END)

graph = graph_builder.compile()
graph.get_graph().draw_mermaid_png(output_file_path="images/3_multiple_node_with_reducer.png")

result = graph.invoke({"messages": "Hi, Welcome!"})
print("Result : ", result)
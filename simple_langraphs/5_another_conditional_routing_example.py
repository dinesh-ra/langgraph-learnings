from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END, add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]
    topic: str

def get_topic(state: State):
    topic = state['messages'][0].content
    return {'topic': topic}

def decide_route(state: State):
    topic = state['topic'].lower()
    print("Topic : ", topic)

    if any(name in topic for name in ['batman', 'superman']):
        return "node_dc"
    elif any(name in topic for name in ['spiderman', 'avengers']):
        return "node_marvel"

    else:
        return "node_others"

def node_dc(state: State):
    print("Inside DC Node")
    topic = state['topic']
    return {
        "messages": f"Let's get into the world of {topic}"
    }

def node_marvel(state: State):
    print("Inside Marvel Node")
    topic = state['topic']
    return{
        "messages": f"Into the world of {topic}"
    }

def node_others(state: State):
    print("Hmmm, neither DC nor Marvel")
    return {
        "messages": f"Seems like you have opted for general topic"
    }

graph_builder = StateGraph(State)

graph_builder.add_node('node_get_topic', get_topic)
graph_builder.add_node('node_dc', node_dc)
graph_builder.add_node('node_marvel', node_marvel)
graph_builder.add_node('node_others', node_others)

graph_builder.add_edge(START, 'node_get_topic')
graph_builder.add_conditional_edges('node_get_topic', decide_route, ['node_dc', 'node_marvel', 'node_others'])
graph_builder.add_edge('node_dc', END)
graph_builder.add_edge('node_marvel', END)
graph_builder.add_edge('node_others', END)

graph = graph_builder.compile()
graph.get_graph().draw_mermaid_png(output_file_path='images/5_another_conditional_routing_example.png')

result = graph.invoke({"messages": "I want to know more about Spiderman"})
print("Result: ", result)
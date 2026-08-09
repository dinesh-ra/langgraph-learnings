from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END, add_messages


class State(TypedDict):
    weather: str

graph_builder = StateGraph(State)

def weather(state: State):
    print("Checking weather..")
    return state

def rainy(state: State):
    print("It is raining take umbrella")
    return state

def sunny(state: State):
    print("It is sunny, apply sunscreen")
    return state

def condition(state: State):
    if state['weather'] == 'sunny':
        return 'sunny'

    elif state['weather'] == 'rainy':
        return 'rainy'

    else:
        raise ValueError("Invalid weather i/p. It should be either sunny or rainy")

graph_builder.add_node('weather', weather)
graph_builder.add_node('sunny', sunny)
graph_builder.add_node('rainy', rainy)

graph_builder.add_edge(START, 'weather')
graph_builder.add_conditional_edges(
    'weather', condition, ['rainy', 'sunny']
)
graph_builder.add_edge('rainy', END)
graph_builder.add_edge('sunny', END)

graph = graph_builder.compile()
graph.get_graph().draw_mermaid_png(output_file_path='images/4_conditional_routing_example.png')
result = graph.invoke({'weather': 'rainy'})

print("Result: ", result)

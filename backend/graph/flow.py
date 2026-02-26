from langgraph.graph import StateGraph
from typing import TypedDict
from llm.agent import call_llm

class ChatState(TypedDict):
    input: str
    output: str

def llm_node(state: ChatState):
    answer = call_llm(state["input"])
    return {"output": answer}

def chat_graph():
    graph = StateGraph(ChatState)
    graph.add_node("llm", llm_node)
    graph.set_entry_point("llm")
    graph.set_finish_point("llm")
    return graph.compile()

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

llm = ChatOllama(
    model="gemma2:9b",
    temperature=0.3
)

def call_llm(user_input: str) -> str:
    response = llm.invoke([
        HumanMessage(content=user_input)
    ])
    return response.content

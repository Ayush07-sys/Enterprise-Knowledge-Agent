
from langgraph.graph import StateGraph
from langchain_ollama import ChatOllama

print("LangGraph import: SUCCESS")

llm = ChatOllama(
    model="qwen3:4b",
    base_url="http://localhost:11434",
    temperature=0
)

try:
    test_llm = llm.bind_tools([])

    print("Ollama tool binding: SUCCESS")

except Exception as error:
    print("Ollama tool binding: FAILED")
    print(error)

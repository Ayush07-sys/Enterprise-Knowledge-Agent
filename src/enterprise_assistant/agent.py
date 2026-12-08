
import os

from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage

from langgraph.graph import StateGraph, START, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition

from src.enterprise_assistant.agent_tools import AGENT_TOOLS


# --------------------------------------------------
# 1. Initialize the local reasoning model
# --------------------------------------------------

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

llm = ChatOllama(
    model="qwen3:4b",
    base_url=OLLAMA_BASE_URL,
    temperature=0
)

# Give the model access to our registered tools.
llm_with_tools = llm.bind_tools(AGENT_TOOLS)


# --------------------------------------------------
# 2. Define the agent instructions
# --------------------------------------------------

SYSTEM_PROMPT = """
You are the Northstar Technologies Enterprise AI Assistant.

You can use two tools:

1. search_company_knowledge
   Use this for company policies, procedures, rules,
   guidelines and internal documentation.

2. query_business_data
   Use this for structured business information,
   employee counts, IT tickets, purchase orders,
   support cases and customer statistics.

YOUR RESPONSIBILITIES:

- Understand the user's question before answering.
- Use the appropriate tool for company-specific facts.
- Use both tools when a question requires policy
  information and structured business data.
- Never invent company statistics or policies.
- Only use information returned by the tools.
- If the tools cannot provide sufficient evidence,
  clearly explain the limitation.
- Preserve document citations returned by the RAG tool.
- Explain numerical results clearly.
- Never invent a database query name.
- For unrelated questions, explain that your scope
  is Northstar Technologies internal knowledge and data.

You are an enterprise assistant. Be accurate,
transparent and concise.
"""


# --------------------------------------------------
# 3. Define the assistant node
# --------------------------------------------------

def assistant_node(state: MessagesState):

    messages = [
        SystemMessage(content=SYSTEM_PROMPT)
    ] + state["messages"]

    response = llm_with_tools.invoke(messages)

    return {"messages": [response]}


# --------------------------------------------------
# 4. Build the LangGraph workflow
# --------------------------------------------------

builder = StateGraph(MessagesState)

builder.add_node("assistant", assistant_node)

builder.add_node(
    "tools",
    ToolNode(AGENT_TOOLS)
)

builder.add_edge(START, "assistant")

builder.add_conditional_edges(
    "assistant",
    tools_condition
)

builder.add_edge("tools", "assistant")


# Compile the graph.
agent = builder.compile()


# --------------------------------------------------
# 5. Create a reusable question function
# --------------------------------------------------

def ask_agent(question: str):

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": question}
            ]
        },
        config={
            "recursion_limit": 8
        }
    )

    return result["messages"][-1].content


# --------------------------------------------------
# 6. Run an interactive terminal assistant
# --------------------------------------------------

if __name__ == "__main__":

    print("\nNorthstar Technologies AI Assistant")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Assistant: Goodbye!")
            break

        try:
            answer = ask_agent(question)

            print(f"\nAssistant: {answer}\n")

        except Exception as error:
            print(f"\nAgent error: {error}\n")

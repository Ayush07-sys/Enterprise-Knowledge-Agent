
from langchain_core.tools import tool

from src.enterprise_assistant.rag import generate_answer
from src.enterprise_assistant.data_tools import StructuredDataEngine


# Create one DuckDB engine for the application.
data_engine = StructuredDataEngine()


@tool
def search_company_knowledge(question: str) -> dict:
    """
    Search Northstar Technologies policy documents and internal
    knowledge. Use this for questions about company policies,
    procedures, rules, guidelines, and documentation.
    """

    return generate_answer(question)


@tool
def query_business_data(query_name: str) -> dict:
    """
    Query Northstar Technologies structured business datasets.

    Only these query names are allowed:

    employees_by_department:
        Employee count grouped by department.

    it_tickets_by_status:
        IT ticket count grouped by status.

    pending_purchase_order_value:
        Count and total value of pending purchase orders.

    purchase_requests_by_department:
        Purchase request counts and requested values by department.

    active_customer_count:
        Total number of active customers.

    critical_support_sla:
        Critical support case count and average SLA hours.

    Never invent a query name. Only use one of the six approved names.
    """

    return data_engine.run_query(query_name)


# Tools available to the LangGraph agent.
AGENT_TOOLS = [
    search_company_knowledge,
    query_business_data
]


if __name__ == "__main__":

    print("Available agent tools:")

    for agent_tool in AGENT_TOOLS:
        print(f"- {agent_tool.name}: {agent_tool.description[:100]}")

    print("\nAgent tools initialized successfully.")

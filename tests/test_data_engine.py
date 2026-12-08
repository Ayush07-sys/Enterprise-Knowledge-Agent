
from src.enterprise_assistant.data_tools import StructuredDataEngine


def test_structured_data_engine():

    engine = StructuredDataEngine()

    try:
        # Test employee count
        result = engine.run_query("employees_by_department")
        total_employees = sum(
            row["employee_count"] for row in result["results"]
        )
        assert total_employees == 25000

        # Test IT ticket count
        result = engine.run_query("it_tickets_by_status")
        total_tickets = sum(
            row["ticket_count"] for row in result["results"]
        )
        assert total_tickets == 100000

        # Test pending purchase orders
        result = engine.run_query("pending_purchase_order_value")
        assert result["results"][0]["pending_orders"] == 5102

        # Test active customers
        result = engine.run_query("active_customer_count")
        assert result["results"][0]["active_customers"] == 39980

        # Test critical support SLA
        result = engine.run_query("critical_support_sla")
        assert result["results"][0]["average_sla_hours"] == 4.0

        # Test query restrictions
        try:
            engine.run_query("DELETE FROM employees")
            assert False, "Unauthorized query was accepted"
        except ValueError:
            pass

        print("All structured data engine tests passed!")

    finally:
        engine.close()


if __name__ == "__main__":
    test_structured_data_engine()

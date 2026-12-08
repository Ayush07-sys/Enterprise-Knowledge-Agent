
from pathlib import Path
import duckdb


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "raw"


# Only these predefined queries can be executed.
ALLOWED_QUERIES = {
    "employees_by_department": """
        SELECT
            department,
            COUNT(*) AS employee_count
        FROM employees
        GROUP BY department
        ORDER BY employee_count DESC
    """,

    "it_tickets_by_status": """
        SELECT
            status,
            COUNT(*) AS ticket_count
        FROM it_tickets
        GROUP BY status
        ORDER BY ticket_count DESC
    """,

    "pending_purchase_order_value": """
        SELECT
            COUNT(*) AS pending_orders,
            ROUND(SUM(amount_usd), 2) AS total_pending_value_usd
        FROM purchase_orders
        WHERE status = 'Pending'
    """,

    "purchase_requests_by_department": """
        SELECT
            department,
            COUNT(*) AS request_count,
            ROUND(SUM(amount_usd), 2) AS requested_value_usd
        FROM purchase_orders
        GROUP BY department
        ORDER BY request_count DESC
    """,

    "active_customer_count": """
        SELECT
            COUNT(*) AS active_customers
        FROM customers
        WHERE account_status = 'Active'
    """,

    "critical_support_sla": """
        SELECT
            COUNT(*) AS critical_cases,
            ROUND(AVG(sla_hours), 2) AS average_sla_hours
        FROM support_cases
        WHERE priority = 'Critical'
    """
}


class StructuredDataEngine:

    def __init__(self):
        self.connection = duckdb.connect(database=":memory:")
        self._load_datasets()

    def _load_datasets(self):
        """Register the eight CSV datasets as DuckDB views."""

        datasets = [
            "employees",
            "it_tickets",
            "it_assets",
            "purchase_orders",
            "approvals",
            "support_cases",
            "security_incidents",
            "customers",
        ]

        for dataset in datasets:
            file_path = DATA_DIR / f"{dataset}.csv"

            if not file_path.exists():
                raise FileNotFoundError(
                    f"Dataset not found: {file_path}"
                )

            relation = self.connection.read_csv(
                str(file_path),
                auto_detect=True
            )

            relation.create_view(dataset, replace=True)

        print("All eight datasets loaded into DuckDB.")

    def run_query(self, query_name):
        """Execute an approved query and return structured results."""

        if query_name not in ALLOWED_QUERIES:
            raise ValueError(
                f"Query not allowed: {query_name}"
            )

        sql = ALLOWED_QUERIES[query_name]

        result = self.connection.execute(sql).fetchdf()

        return {
            "query_name": query_name,
            "row_count": len(result),
            "results": result.to_dict(orient="records")
        }

    def close(self):
        self.connection.close()


if __name__ == "__main__":

    engine = StructuredDataEngine()

    test_queries = [
        "employees_by_department",
        "it_tickets_by_status",
        "pending_purchase_order_value",
        "purchase_requests_by_department",
        "active_customer_count",
        "critical_support_sla",
    ]

    for query_name in test_queries:

        print(f"\n{'=' * 60}")
        print(f"QUERY: {query_name}")
        print("=" * 60)

        output = engine.run_query(query_name)

        for row in output["results"]:
            print(row)

    engine.close()

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

rng = random.Random(42)

DATA_DIR = Path("data/raw")
CASE_COUNT = 100_000

# Load employees
with open(DATA_DIR / "employees.csv", newline="", encoding="utf-8") as f:
    employees = list(csv.DictReader(f))

customer_success_ids = [
    emp["employee_id"]
    for emp in employees
    if emp["department"] == "Customer Success"
]

PRODUCTS = [
    "Northstar Cloud",
    "Northstar Analytics",
    "Northstar AI Platform",
    "Northstar Security",
    "Northstar Data Services",
]

CATEGORIES = [
    "Billing",
    "Technical Issue",
    "Product Guidance",
    "Account Access",
    "Performance",
    "Integration",
]

PRIORITIES = ["Critical", "High", "Medium", "Low"]
PRIORITY_WEIGHTS = [5, 15, 45, 35]

STATUSES = ["Open", "In Progress", "Resolved", "Closed"]
STATUS_WEIGHTS = [10, 15, 45, 30]

SLA_HOURS = {
    "Critical": 4,
    "High": 8,
    "Medium": 24,
    "Low": 72,
}

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2026, 12, 1)


def random_created_date():
    seconds = int((END_DATE - START_DATE).total_seconds())
    return START_DATE + timedelta(seconds=rng.randint(0, seconds))


def generate_support_cases():
    output_file = DATA_DIR / "support_cases.csv"

    fields = [
        "case_id",
        "customer_id",
        "assigned_to",
        "product",
        "category",
        "priority",
        "status",
        "sla_hours",
        "created_at",
        "resolved_at",
        "satisfaction_score",
    ]

    with output_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

        for number in range(1, CASE_COUNT + 1):
            priority = rng.choices(
                PRIORITIES, weights=PRIORITY_WEIGHTS, k=1
            )[0]

            status = rng.choices(
                STATUSES, weights=STATUS_WEIGHTS, k=1
            )[0]

            created_at = random_created_date()

            if status in ["Resolved", "Closed"]:
                resolved_at = (
                    created_at + timedelta(hours=rng.randint(1, 120))
                )
                resolved_value = resolved_at.isoformat()
                satisfaction = rng.randint(1, 5)
            else:
                resolved_value = ""
                satisfaction = ""

            writer.writerow({
                "case_id": f"CASE-{number:07d}",
                "customer_id": f"CUST-{rng.randint(1, 50000):07d}",
                "assigned_to": rng.choice(customer_success_ids),
                "product": rng.choice(PRODUCTS),
                "category": rng.choice(CATEGORIES),
                "priority": priority,
                "status": status,
                "sla_hours": SLA_HOURS[priority],
                "created_at": created_at.isoformat(),
                "resolved_at": resolved_value,
                "satisfaction_score": satisfaction,
            })

    print(f"Created {output_file}: {CASE_COUNT:,} records")


if __name__ == "__main__":
    generate_support_cases()
    print("Support case generation completed.")
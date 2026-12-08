import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(42)

DATA_DIR = Path("data/raw")
ORDER_COUNT = 50_000

with open(DATA_DIR / "employees.csv", newline="", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

VENDORS = [
    "TechSource Global",
    "CloudCore Solutions",
    "NexGen Systems",
    "OfficeWorks",
    "SecureNet Technologies",
    "DataSphere Inc",
    "Global Infrastructure Ltd",
    "Enterprise Supplies Co",
]

STATUSES = ["Pending", "Approved", "Rejected", "Completed"]
STATUS_WEIGHTS = [10, 20, 10, 60]

START_DATE = date(2025, 1, 1)
END_DATE = date(2026, 11, 30)


def random_date():
    days = (END_DATE - START_DATE).days
    return START_DATE + timedelta(days=rng.randint(0, days))


def generate_purchase_orders():
    output_file = DATA_DIR / "purchase_orders.csv"

    with output_file.open("w", newline="", encoding="utf-8") as file:
        fields = [
            "purchase_order_id",
            "requested_by",
            "department",
            "vendor",
            "description",
            "amount_usd",
            "status",
            "requested_date",
        ]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for number in range(1, ORDER_COUNT + 1):
            employee = rng.choice(employees)

            writer.writerow({
                "purchase_order_id": f"PO-{number:07d}",
                "requested_by": employee["employee_id"],
                "department": employee["department"],
                "vendor": rng.choice(VENDORS),
                "description": rng.choice([
                    "Hardware procurement",
                    "Software subscription",
                    "Cloud infrastructure",
                    "Office equipment",
                    "Security services",
                    "Professional services",
                    "IT maintenance",
                ]),
                "amount_usd": round(rng.uniform(100, 50000), 2),
                "status": rng.choices(
                    STATUSES,
                    weights=STATUS_WEIGHTS,
                    k=1
                )[0],
                "requested_date": random_date().isoformat(),
            })

    print(f"Created {output_file}: {ORDER_COUNT:,} records")


if __name__ == "__main__":
    generate_purchase_orders()
    print("Purchase order generation completed.")
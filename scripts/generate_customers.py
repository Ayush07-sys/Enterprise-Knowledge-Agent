import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(42)

DATA_DIR = Path("data/raw")
CUSTOMER_COUNT = 50_000

COMPANY_TYPES = [
    "Startup",
    "Small Business",
    "Mid-Market",
    "Enterprise",
]

COUNTRIES = [
    ("United States", "USA"),
    ("United Kingdom", "UK"),
    ("India", "IND"),
    ("Singapore", "SGP"),
    ("Canada", "CAN"),
    ("Germany", "DEU"),
]

INDUSTRIES = [
    "Technology",
    "Financial Services",
    "Healthcare",
    "Retail",
    "Manufacturing",
    "Education",
    "Telecommunications",
    "Professional Services",
    "Media",
    "Government",
]

STATUSES = ["Active", "Inactive", "Suspended"]


def generate_customers():
    output_file = DATA_DIR / "customers.csv"

    fields = [
        "customer_id",
        "company_name",
        "company_type",
        "industry",
        "country",
        "country_code",
        "account_status",
        "customer_since",
    ]

    with output_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

        for number in range(1, CUSTOMER_COUNT + 1):
            country, country_code = rng.choice(COUNTRIES)

            customer_number = f"{number:07d}"

            writer.writerow({
                "customer_id": f"CUST-{customer_number}",
                "company_name": f"Customer Corporation {customer_number}",
                "company_type": rng.choices(
                    COMPANY_TYPES,
                    weights=[25, 35, 25, 15],
                    k=1,
                )[0],
                "industry": rng.choice(INDUSTRIES),
                "country": country,
                "country_code": country_code,
                "account_status": rng.choices(
                    STATUSES,
                    weights=[80, 15, 5],
                    k=1,
                )[0],
                "customer_since": (
                    date(2020, 1, 1)
                    + timedelta(days=rng.randint(0, 2529))
                ).isoformat(),
            })

    print(f"Created {output_file}: {CUSTOMER_COUNT:,} customers")


if __name__ == "__main__":
    generate_customers()
    print("Customer generation completed.")
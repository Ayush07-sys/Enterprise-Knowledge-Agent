import csv
import random
from datetime import date, timedelta
from pathlib import Path

# Reproducible generation
rng = random.Random(42)

OUTPUT_DIR = Path("data/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Northstar department structure
DEPARTMENTS = {
    "Engineering": 7000,
    "Sales": 4000,
    "Customer Success": 3000,
    "IT": 2000,
    "HR": 1500,
    "Finance": 1500,
    "Security": 1500,
    "Product": 2000,
    "Operations": 1500,
    "Legal & Compliance": 1000,
}

# 12 offices across 6 countries
OFFICES = [
    ("New York", "USA"),
    ("San Francisco", "USA"),
    ("Austin", "USA"),
    ("London", "UK"),
    ("Manchester", "UK"),
    ("Bengaluru", "India"),
    ("Chennai", "India"),
    ("Singapore", "Singapore"),
    ("Toronto", "Canada"),
    ("Vancouver", "Canada"),
    ("Berlin", "Germany"),
    ("Munich", "Germany"),
]

FIRST_NAMES = [
    "Alex", "Jordan", "Taylor", "Morgan", "Sam",
    "Riya", "Arjun", "Priya", "Daniel", "Emma",
    "Noah", "Olivia", "Aarav", "Maya", "Lucas",
]

LAST_NAMES = [
    "Smith", "Johnson", "Brown", "Davis", "Wilson",
    "Sharma", "Patel", "Kumar", "Anderson", "Thomas",
    "Martin", "Lee", "Garcia", "Clark", "Lewis",
]

START_DATE = date(2018, 1, 1)
END_DATE = date(2026, 1, 1)


def random_hire_date():
    days = (END_DATE - START_DATE).days
    return START_DATE + timedelta(days=rng.randint(0, days))


def generate_employees():
    employees = []
    employee_number = 1

    for department, employee_count in DEPARTMENTS.items():
        for _ in range(employee_count):
            first_name = rng.choice(FIRST_NAMES)
            last_name = rng.choice(LAST_NAMES)
            office, country = rng.choice(OFFICES)

            employees.append({
                "employee_id": f"NTH-{employee_number:06d}",
                "first_name": first_name,
                "last_name": last_name,
                "email": (
                    f"{first_name.lower()}.{last_name.lower()}."
                    f"{employee_number}@northstar.example"
                ),
                "department": department,
                "job_title": (
                    "Manager" if rng.random() < 0.08 else "Employee"
                ),
                "office": office,
                "country": country,
                "hire_date": random_hire_date().isoformat(),
                "employment_status": (
                    "Active" if rng.random() < 0.95 else "Inactive"
                ),
            })

            employee_number += 1

    return employees


def save_csv(filename, records):
    if not records:
        return

    output_path = OUTPUT_DIR / filename

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

    print(f"Created {output_path}: {len(records):,} records")


if __name__ == "__main__":
    employees = generate_employees()
    save_csv("employees.csv", employees)

    print("\nEmployee generation completed.")
    print(f"Total employees: {len(employees):,}")
import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(42)

DATA_DIR = Path("data/raw")
ASSET_COUNT = 50_000

# Load employee records
with open(DATA_DIR / "employees.csv", newline="", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

ASSET_TYPES = {
    "Laptop": ["Dell", "HP", "Lenovo", "Apple"],
    "Desktop": ["Dell", "HP", "Lenovo"],
    "Monitor": ["Dell", "Samsung", "LG"],
    "Mobile": ["Apple", "Samsung", "Google"],
    "Server": ["Dell", "HPE", "Lenovo"],
    "Network Equipment": ["Cisco", "Juniper", "Ubiquiti"],
}

MODELS = {
    "Laptop": ["Latitude 7450", "ThinkPad T14", "EliteBook 840", "MacBook Pro"],
    "Desktop": ["OptiPlex 7010", "ThinkCentre M90", "ProDesk 600"],
    "Monitor": ["UltraSharp 27", "ViewFinity 27", "UltraFine 27"],
    "Mobile": ["iPhone 16", "Galaxy S25", "Pixel 9"],
    "Server": ["PowerEdge R760", "ProLiant DL380", "ThinkSystem SR650"],
    "Network Equipment": ["Catalyst 9300", "EX3400", "UniFi Pro"],
}

STATUSES = ["Active", "In Repair", "Retired", "In Stock"]
STATUS_WEIGHTS = [75, 8, 7, 10]

START_DATE = date(2021, 1, 1)
END_DATE = date(2026, 11, 30)


def random_purchase_date():
    days = (END_DATE - START_DATE).days
    return START_DATE + timedelta(days=rng.randint(0, days))


def generate_assets():
    output_file = DATA_DIR / "it_assets.csv"

    with output_file.open("w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "asset_id", "serial_number", "asset_type",
            "manufacturer", "model", "assigned_employee_id",
            "office", "country", "purchase_date",
            "warranty_expiry", "asset_status"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for number in range(1, ASSET_COUNT + 1):
            asset_type = rng.choice(list(ASSET_TYPES))
            manufacturer = rng.choice(ASSET_TYPES[asset_type])
            model = rng.choice(MODELS[asset_type])

            # 90% of assets are assigned to an employee
            employee = rng.choice(employees) if rng.random() < 0.90 else None

            if employee:
                employee_id = employee["employee_id"]
                office = employee["office"]
                country = employee["country"]
            else:
                employee_id = ""
                employee = rng.choice(employees)
                office = employee["office"]
                country = employee["country"]

            purchase_date = random_purchase_date()
            warranty_years = rng.randint(1, 5)
            warranty_expiry = purchase_date + timedelta(
                days=365 * warranty_years
            )

            writer.writerow({
                "asset_id": f"AST-{number:07d}",
                "serial_number": f"NST-{number:010d}",
                "asset_type": asset_type,
                "manufacturer": manufacturer,
                "model": model,
                "assigned_employee_id": employee_id,
                "office": office,
                "country": country,
                "purchase_date": purchase_date.isoformat(),
                "warranty_expiry": warranty_expiry.isoformat(),
                "asset_status": rng.choices(
                    STATUSES, weights=STATUS_WEIGHTS, k=1
                )[0],
            })

    print(f"Created {output_file}: {ASSET_COUNT:,} records")


if __name__ == "__main__":
    generate_assets()
    print("IT asset generation completed.")
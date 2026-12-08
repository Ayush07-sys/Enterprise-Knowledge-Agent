import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

rng = random.Random(42)

DATA_DIR = Path("data/raw")
TICKET_COUNT = 100_000

# Load employee records
with (DATA_DIR / "employees.csv").open(
    "r", newline="", encoding="utf-8"
) as file:
    employees = list(csv.DictReader(file))

# Separate employees by role
all_employee_ids = [
    emp["employee_id"] for emp in employees
]

it_employee_ids = [
    emp["employee_id"]
    for emp in employees
    if emp["department"] == "IT"
]

CATEGORIES = [
    "Hardware",
    "Software",
    "Network",
    "Access Management",
    "Email",
    "Database",
    "Security",
    "Cloud Services",
]

ISSUES = {
    "Hardware": [
        "Laptop not powering on",
        "Keyboard malfunction",
        "Monitor display issue",
    ],
    "Software": [
        "Application crashing",
        "Software installation request",
        "System performance issue",
    ],
    "Network": [
        "Unable to connect to VPN",
        "Slow internet connection",
        "Network connectivity failure",
    ],
    "Access Management": [
        "Password reset request",
        "Account locked",
        "Permission access request",
    ],
    "Email": [
        "Email delivery failure",
        "Mailbox storage full",
        "Email synchronization issue",
    ],
    "Database": [
        "Database connection failure",
        "Query performance issue",
        "Database access request",
    ],
    "Security": [
        "Suspicious login activity",
        "Multi-factor authentication issue",
        "Security software alert",
    ],
    "Cloud Services": [
        "Cloud service unavailable",
        "Storage access failure",
        "Cloud resource configuration issue",
    ],
}

PRIORITIES = ["P1", "P2", "P3", "P4"]
PRIORITY_WEIGHTS = [5, 15, 45, 35]

STATUSES = ["Open", "In Progress", "Resolved", "Closed"]
STATUS_WEIGHTS = [10, 15, 45, 30]

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2026, 12, 1)


def random_created_date():
    seconds = int((END_DATE - START_DATE).total_seconds())
    return START_DATE + timedelta(
        seconds=rng.randint(0, seconds)
    )


def generate_tickets():
    tickets = []

    for number in range(1, TICKET_COUNT + 1):
        category = rng.choice(CATEGORIES)
        priority = rng.choices(
            PRIORITIES,
            weights=PRIORITY_WEIGHTS,
            k=1
        )[0]

        status = rng.choices(
            STATUSES,
            weights=STATUS_WEIGHTS,
            k=1
        )[0]

        created_at = random_created_date()

        # Unresolved tickets have no resolution timestamp
        if status in ["Resolved", "Closed"]:
            resolution_hours = rng.randint(1, 120)
            resolved_at = created_at + timedelta(
                hours=resolution_hours
            )
            resolved_at = resolved_at.isoformat()
        else:
            resolved_at = ""

        tickets.append({
            "ticket_id": f"IT-{number:07d}",
            "reported_by": rng.choice(all_employee_ids),
            "assigned_to": rng.choice(it_employee_ids),
            "category": category,
            "description": rng.choice(ISSUES[category]),
            "priority": priority,
            "status": status,
            "created_at": created_at.isoformat(),
            "resolved_at": resolved_at,
        })

    return tickets


def save_tickets(tickets):
    output_file = DATA_DIR / "it_tickets.csv"

    with output_file.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=tickets[0].keys()
        )
        writer.writeheader()
        writer.writerows(tickets)

    print(f"Created {output_file}: {len(tickets):,} records")


if __name__ == "__main__":
    tickets = generate_tickets()
    save_tickets(tickets)
    print("IT ticket generation completed.")
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

rng = random.Random(42)

DATA_DIR = Path("data/raw")
INCIDENT_COUNT = 10_000

# Load employees
with open(DATA_DIR / "employees.csv", newline="", encoding="utf-8") as f:
    employees = list(csv.DictReader(f))

employee_ids = [e["employee_id"] for e in employees]

security_ids = [
    e["employee_id"]
    for e in employees
    if e["department"] == "Security"
]

CATEGORIES = [
    "Phishing",
    "Unauthorized Access",
    "Malware",
    "Data Exposure",
    "Insider Threat",
    "Network Intrusion",
    "Credential Compromise",
    "Policy Violation",
]

SEVERITIES = ["Critical", "High", "Medium", "Low"]
SEVERITY_WEIGHTS = [5, 15, 45, 35]

STATUSES = [
    "Reported",
    "Under Investigation",
    "Contained",
    "Resolved",
    "Closed",
]

STATUS_WEIGHTS = [10, 15, 15, 35, 25]

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2026, 12, 1)


def random_detected_date():
    seconds = int((END_DATE - START_DATE).total_seconds())
    return START_DATE + timedelta(seconds=rng.randint(0, seconds))


def generate_incidents():
    output_file = DATA_DIR / "security_incidents.csv"

    fields = [
        "incident_id",
        "reported_by",
        "assigned_to",
        "category",
        "severity",
        "status",
        "business_impact",
        "detected_at",
        "resolved_at",
    ]

    with output_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

        for number in range(1, INCIDENT_COUNT + 1):
            status = rng.choices(
                STATUSES, weights=STATUS_WEIGHTS, k=1
            )[0]

            detected_at = random_detected_date()

            if status in ["Resolved", "Closed"]:
                resolved_at = (
                    detected_at + timedelta(hours=rng.randint(1, 168))
                ).isoformat()
            else:
                resolved_at = ""

            writer.writerow({
                "incident_id": f"SEC-{number:07d}",
                "reported_by": rng.choice(employee_ids),
                "assigned_to": rng.choice(security_ids),
                "category": rng.choice(CATEGORIES),
                "severity": rng.choices(
                    SEVERITIES, weights=SEVERITY_WEIGHTS, k=1
                )[0],
                "status": status,
                "business_impact": rng.choice([
                    "No business disruption",
                    "Limited operational impact",
                    "Department-level disruption",
                    "Multiple departments affected",
                    "Potential data exposure",
                ]),
                "detected_at": detected_at.isoformat(),
                "resolved_at": resolved_at,
            })

    print(f"Created {output_file}: {INCIDENT_COUNT:,} records")


if __name__ == "__main__":
    generate_incidents()
    print("Security incident generation completed.")
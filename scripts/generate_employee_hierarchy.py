import csv
import random
from pathlib import Path

rng = random.Random(42)

DATA_DIR = Path("data/raw")
employee_file = DATA_DIR / "employees.csv"

with employee_file.open(
    "r", newline="", encoding="utf-8"
) as file:
    employees = list(csv.DictReader(file))

# Group employees by department
departments = {}

for employee in employees:
    departments.setdefault(employee["department"], []).append(employee)

# Build hierarchy
for department, members in departments.items():

    # Select department head
    head = members[0]
    head["job_title"] = "Department Head"
    head["management_level"] = 1
    head["manager_id"] = ""

    # Select managers from remaining employees
    remaining = members[1:]
    manager_count = max(1, int(len(members) * 0.08))

    managers = remaining[:manager_count]

    for manager in managers:
        manager["job_title"] = "Manager"
        manager["management_level"] = 2
        manager["manager_id"] = head["employee_id"]

    # Assign remaining employees to managers
    for employee in remaining[manager_count:]:
        employee["job_title"] = "Employee"
        employee["management_level"] = 3

        manager = rng.choice(managers)
        employee["manager_id"] = manager["employee_id"]

# Save updated employee data
fields = list(employees[0].keys())

with employee_file.open(
    "w", newline="", encoding="utf-8"
) as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(employees)

print("Employee hierarchy generated successfully.")
print(f"Total employees: {len(employees):,}")
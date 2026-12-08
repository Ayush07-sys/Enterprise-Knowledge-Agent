import csv
import random
from pathlib import Path

rng = random.Random(42)

DATA_DIR = Path("data/raw")

# Load source datasets
with open(DATA_DIR / "employees.csv", newline="", encoding="utf-8") as f:
    employees = list(csv.DictReader(f))

with open(DATA_DIR / "purchase_orders.csv", newline="", encoding="utf-8") as f:
    purchase_orders = list(csv.DictReader(f))

# Manager lookup
managers = {
    emp["employee_id"]: emp["manager_id"]
    for emp in employees
    if emp["management_level"] == "2"
}

# Finance approvers
finance_approvers = [
    emp["employee_id"]
    for emp in employees
    if emp["department"] == "Finance"
    and emp["management_level"] in ["1", "2"]
]

approvals = []
approval_number = 1

for order in purchase_orders:

    requester_id = order["requested_by"]
    requester = next(
        emp for emp in employees
        if emp["employee_id"] == requester_id
    )

    manager_id = requester["manager_id"]

    # Department heads report to no manager.
    if not manager_id:
        manager_id = requester_id

    amount = float(order["amount_usd"])
    order_status = order["status"]

    if order_status == "Rejected":
        manager_status = "Rejected"
    elif order_status == "Pending":
        manager_status = "Pending"
    else:
        manager_status = "Approved"

    approvals.append({
        "approval_id": f"APR-{approval_number:08d}",
        "purchase_order_id": order["purchase_order_id"],
        "approver_id": manager_id,
        "approval_level": "Manager",
        "approval_status": manager_status,
        "approval_amount_usd": amount,
    })

    approval_number += 1

    # Finance approval for orders above $5,000
    if amount > 5000:

        if order_status == "Rejected":
            finance_status = "Not Required - Rejected"
        elif order_status == "Pending":
            finance_status = "Pending"
        else:
            finance_status = "Approved"

        finance_approver = rng.choice(finance_approvers)

        approvals.append({
            "approval_id": f"APR-{approval_number:08d}",
            "purchase_order_id": order["purchase_order_id"],
            "approver_id": finance_approver,
            "approval_level": "Finance",
            "approval_status": finance_status,
            "approval_amount_usd": amount,
        })

        approval_number += 1


# Save approvals
output_file = DATA_DIR / "approvals.csv"

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=approvals[0].keys()
    )
    writer.writeheader()
    writer.writerows(approvals)

print(f"Created {output_file}: {len(approvals):,} records")
print("Approval generation completed.")
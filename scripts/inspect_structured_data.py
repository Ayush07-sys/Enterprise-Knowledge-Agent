
from pathlib import Path
import duckdb

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "raw"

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

connection = duckdb.connect(database=":memory:")

for dataset in datasets:
    file_path = DATA_DIR / f"{dataset}.csv"

    print(f"\n{'=' * 60}")
    print(f"DATASET: {dataset.upper()}")
    print("=" * 60)

    schema = connection.execute(
        "DESCRIBE SELECT * FROM read_csv_auto(?)",
        [str(file_path)]
    ).fetchdf()

    print(schema[["column_name", "column_type"]].to_string(index=False))

    row_count = connection.execute(
        "SELECT COUNT(*) FROM read_csv_auto(?)",
        [str(file_path)]
    ).fetchone()[0]

    print(f"\nTotal rows: {row_count:,}")

connection.close()

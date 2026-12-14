
from pathlib import Path

from database import get_connection


def transform_silver():

    project_root = Path(__file__).resolve().parent.parent
    sql_path = project_root / "sql" / "04_transform_silver.sql"

    if not sql_path.exists():
        raise FileNotFoundError(sql_path)

    conn = get_connection()

    try:
        sql_script = sql_path.read_text(encoding="utf-8")

        conn.execute(sql_script)

        valid_count = conn.execute(
            "SELECT COUNT(*) FROM silver_positions_test"
        ).fetchone()[0]

        rejected_count = conn.execute(
            "SELECT COUNT(*) FROM rejected_positions_test"
        ).fetchone()[0]

        print("Silver transformation completed.")
        print(f"Valid records: {valid_count}")
        print(f"Rejected records: {rejected_count}")

    finally:
        conn.close()


if __name__ == "__main__":
    transform_silver()

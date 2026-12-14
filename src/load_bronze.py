
from pathlib import Path

from database import get_connection


def load_bronze():
    """
    Load synthetic investment positions into Bronze.
    """

    project_root = Path(__file__).resolve().parent.parent

    csv_path = project_root / "data" / "raw" / "positions.csv"
    sql_path = project_root / "sql" / "01_create_bronze.sql"

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV not found: {csv_path}")

    if not sql_path.exists():
        raise FileNotFoundError(f"SQL file not found: {sql_path}")

    conn = get_connection()

    try:
        # Create the Bronze table
        create_table_sql = sql_path.read_text(encoding="utf-8")
        conn.execute(create_table_sql)

        # Reload data to avoid duplicate records on reruns
        conn.execute("BEGIN TRANSACTION")

        conn.execute("DELETE FROM bronze_positions")

        conn.execute(
            """
            INSERT INTO bronze_positions
            SELECT
                CAST(as_of_date AS DATE),
                portfolio_id,
                security_id,
                security_name,
                asset_class,
                CAST(quantity AS DOUBLE),
                CAST(price AS DOUBLE),
                currency
            FROM read_csv_auto(?)
            """,
            [str(csv_path)]
        )

        conn.execute("COMMIT")

        # Validate the number of loaded records
        result = conn.execute(
            "SELECT COUNT(*) FROM bronze_positions"
        ).fetchone()

        print(f"Bronze records loaded: {result[0]}")

    except Exception:
        conn.execute("ROLLBACK")
        raise

    finally:
        conn.close()


if __name__ == "__main__":
    load_bronze()

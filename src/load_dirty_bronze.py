
from pathlib import Path

from database import get_connection


def load_dirty_bronze():

    project_root = Path(__file__).resolve().parent.parent
    csv_path = project_root / "data" / "raw" / "positions_dirty.csv"

    if not csv_path.exists():
        raise FileNotFoundError(csv_path)

    conn = get_connection()

    try:
        conn.execute("DROP TABLE IF EXISTS bronze_positions_test")

        conn.execute(
            """
            CREATE TABLE bronze_positions_test AS
            SELECT *
            FROM read_csv_auto(
                ?,
                nullstr = ''
            )
            """,
            [str(csv_path)]
        )

        count = conn.execute(
            "SELECT COUNT(*) FROM bronze_positions_test"
        ).fetchone()[0]

        print(f"Test Bronze records loaded: {count}")

    finally:
        conn.close()


if __name__ == "__main__":
    load_dirty_bronze()

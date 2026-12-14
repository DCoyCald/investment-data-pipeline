
from pathlib import Path

from database import get_connection


def prepare_production_silver():

    project_root = Path(__file__).resolve().parent.parent
    sql_path = (
        project_root
        / "sql"
        / "06_transform_production_silver.sql"
    )

    conn = get_connection()

    try:
        sql_script = sql_path.read_text(encoding="utf-8")
        conn.execute(sql_script)

        count = conn.execute(
            "SELECT COUNT(*) FROM silver_positions"
        ).fetchone()[0]

        print(f"Production Silver records: {count}")

    finally:
        conn.close()


if __name__ == "__main__":
    prepare_production_silver()


import duckdb
from pathlib import Path


def get_connection():
    """
    Create or connect to the investment database.
    """

    database_path = Path("data/investments.duckdb")

    database_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = duckdb.connect(
        str(database_path)
    )

    return connection


if __name__ == "__main__":

    conn = get_connection()

    print("Successfully connected to DuckDB!")

    conn.close()

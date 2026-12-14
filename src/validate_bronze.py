
from pathlib import Path

from database import get_connection


def validate_bronze():

    conn = get_connection()

    try:
        print("\n--- TOTAL POSITIONS ---")

        result = conn.execute(
            """
            SELECT COUNT(*)
            FROM bronze_positions
            """
        ).fetchone()

        print(f"Total positions: {result[0]}")

        print("\n--- INVESTMENT POSITIONS ---")

        result = conn.execute(
            """
            SELECT
                portfolio_id,
                security_name,
                asset_class,
                quantity,
                price
            FROM bronze_positions
            ORDER BY portfolio_id, security_id
            """
        ).fetchall()

        for row in result:
            print(row)

        print("\n--- POSITIONS BY PORTFOLIO ---")

        result = conn.execute(
            """
            SELECT
                portfolio_id,
                COUNT(*) AS number_of_positions
            FROM bronze_positions
            GROUP BY portfolio_id
            ORDER BY portfolio_id
            """
        ).fetchall()

        for row in result:
            print(row)

    finally:
        conn.close()


if __name__ == "__main__":
    validate_bronze()

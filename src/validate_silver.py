
from database import get_connection


def validate_silver():

    conn = get_connection()

    try:
        print("\n--- VALID POSITIONS ---")

        rows = conn.execute(
            """
            SELECT
                portfolio_id,
                security_name,
                quantity,
                price,
                market_value
            FROM silver_positions_test
            ORDER BY portfolio_id
            """
        ).fetchall()

        for row in rows:
            print(row)

        print("\n--- REJECTED POSITIONS ---")

        rows = conn.execute(
            """
            SELECT
                security_name,
                validation_status
            FROM rejected_positions_test
            """
        ).fetchall()

        for row in rows:
            print(row)

        print("\n--- TOTAL MARKET VALUE ---")

        total = conn.execute(
            """
            SELECT SUM(market_value)
            FROM silver_positions_test
            """
        ).fetchone()[0]

        print(f"Total market value: ${total:,.2f}")

    finally:
        conn.close()


if __name__ == "__main__":
    validate_silver()

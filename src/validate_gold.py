
from database import get_connection


def validate_gold():

    conn = get_connection()

    try:
        print("\n--- PORTFOLIO SUMMARY ---")

        rows = conn.execute(
            """
            SELECT
                portfolio_id,
                total_positions,
                portfolio_value
            FROM gold_portfolio_summary
            ORDER BY portfolio_id
            """
        ).fetchall()

        for row in rows:
            print(row)

        print("\n--- ASSET ALLOCATION ---")

        rows = conn.execute(
            """
            SELECT
                portfolio_id,
                asset_class,
                asset_class_value,
                allocation_percentage
            FROM gold_asset_allocation
            ORDER BY portfolio_id, asset_class
            """
        ).fetchall()

        for row in rows:
            print(row)

        print("\n--- TOTAL INVESTMENT VALUE ---")

        total = conn.execute(
            """
            SELECT SUM(market_value)
            FROM gold_positions
            """
        ).fetchone()[0]

        print(f"Total investment value: ${total:,.2f}")

    finally:
        conn.close()


if __name__ == "__main__":
    validate_gold()


from pathlib import Path
import duckdb


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "data" / "investments.duckdb"


def get_connection():
    return duckdb.connect(str(DATABASE_PATH), read_only=True)


def test_gold_positions_has_six_records():
    conn = get_connection()

    try:
        result = conn.execute(
            "SELECT COUNT(*) FROM gold_positions"
        ).fetchone()[0]

        assert result == 6

    finally:
        conn.close()


def test_portfolio_values_are_correct():
    conn = get_connection()

    try:
        results = conn.execute(
            """
            SELECT portfolio_id, portfolio_value
            FROM gold_portfolio_summary
            ORDER BY portfolio_id
            """
        ).fetchall()

        assert results == [
            ("PORT001", 7000.0),
            ("PORT002", 7000.0),
        ]

    finally:
        conn.close()


def test_total_investment_value_is_correct():
    conn = get_connection()

    try:
        result = conn.execute(
            """
            SELECT SUM(market_value)
            FROM gold_positions
            """
        ).fetchone()[0]

        assert float(result) == 14000.0

    finally:
        conn.close()


def test_asset_allocation_sums_to_100_percent():
    conn = get_connection()

    try:
        results = conn.execute(
            """
            SELECT
                portfolio_id,
                SUM(allocation_percentage)
            FROM gold_asset_allocation
            GROUP BY portfolio_id
            """
        ).fetchall()

        for portfolio_id, allocation in results:
            assert abs(float(allocation) - 100.0) <= 0.01

    finally:
        conn.close()

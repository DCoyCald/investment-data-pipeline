
from pathlib import Path

from database import get_connection
from logger import get_logger


logger = get_logger("gold_pipeline")


def build_gold():

    project_root = Path(__file__).resolve().parent.parent

    sql_files = [
        "07_create_gold_positions.sql",
        "08_portfolio_summary.sql",
        "09_asset_allocation.sql",
    ]

    logger.info("Gold pipeline started")

    conn = get_connection()

    try:
        for file_name in sql_files:

            sql_path = project_root / "sql" / file_name

            logger.info("Executing %s", file_name)

            sql_script = sql_path.read_text(
                encoding="utf-8"
            )

            conn.execute(sql_script)

            logger.info("Successfully executed %s", file_name)

        logger.info("Gold pipeline completed successfully")

    except Exception:
        logger.exception("Gold pipeline failed")
        raise

    finally:
        conn.close()


if __name__ == "__main__":
    build_gold()

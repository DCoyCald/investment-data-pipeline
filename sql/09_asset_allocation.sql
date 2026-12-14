
CREATE OR REPLACE TABLE gold_asset_allocation AS

WITH allocation_data AS (

    SELECT
        as_of_date,
        portfolio_id,
        currency,
        asset_class,

        SUM(market_value) AS asset_class_value

    FROM gold_positions

    GROUP BY
        as_of_date,
        portfolio_id,
        currency,
        asset_class
)

SELECT
    as_of_date,
    portfolio_id,
    currency,
    asset_class,
    asset_class_value,

    ROUND(
        100.0 * asset_class_value
        / SUM(asset_class_value) OVER (
            PARTITION BY
                as_of_date,
                portfolio_id,
                currency
        ),
        2
    ) AS allocation_percentage

FROM allocation_data;

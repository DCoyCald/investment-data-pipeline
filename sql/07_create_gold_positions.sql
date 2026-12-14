
CREATE OR REPLACE TABLE gold_positions AS

SELECT
    as_of_date,
    portfolio_id,
    security_id,
    security_name,
    asset_class,
    quantity,
    price,
    currency,

    CAST(
        quantity * price
        AS DECIMAL(20, 4)
    ) AS market_value

FROM silver_positions;

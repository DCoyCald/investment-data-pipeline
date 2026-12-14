
CREATE OR REPLACE TABLE gold_portfolio_summary AS

SELECT
    as_of_date,
    portfolio_id,
    currency,

    COUNT(*) AS total_positions,

    SUM(market_value) AS portfolio_value

FROM gold_positions

GROUP BY
    as_of_date,
    portfolio_id,
    currency;

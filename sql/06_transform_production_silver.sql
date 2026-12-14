
CREATE OR REPLACE TABLE silver_positions AS

SELECT
    CAST(as_of_date AS DATE) AS as_of_date,
    TRIM(portfolio_id) AS portfolio_id,
    TRIM(security_id) AS security_id,
    TRIM(security_name) AS security_name,
    TRIM(asset_class) AS asset_class,
    CAST(quantity AS DECIMAL(18, 4)) AS quantity,
    CAST(price AS DECIMAL(18, 4)) AS price,
    UPPER(TRIM(currency)) AS currency

FROM bronze_positions

WHERE
    as_of_date IS NOT NULL
    AND portfolio_id IS NOT NULL
    AND security_id IS NOT NULL
    AND security_name IS NOT NULL
    AND quantity > 0
    AND price > 0
    AND currency = 'USD';

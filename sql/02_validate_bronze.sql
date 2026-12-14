
-- 1. Count the total number of positions
SELECT
    COUNT(*) AS total_positions
FROM bronze_positions;


-- 2. View all investment positions
SELECT
    portfolio_id,
    security_id,
    security_name,
    asset_class,
    quantity,
    price,
    currency
FROM bronze_positions
ORDER BY portfolio_id, security_id;


-- 3. Count positions by portfolio
SELECT
    portfolio_id,
    COUNT(*) AS number_of_positions
FROM bronze_positions
GROUP BY portfolio_id
ORDER BY portfolio_id;

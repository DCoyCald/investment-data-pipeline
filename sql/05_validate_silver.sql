
-- 1. Valid records

SELECT *
FROM silver_positions_test;


-- 2. Rejected records and reasons

SELECT
    security_id,
    security_name,
    validation_status
FROM rejected_positions_test;


-- 3. Count records by validation result

SELECT
    validation_status,
    COUNT(*) AS total_records
FROM classified_positions
GROUP BY validation_status
ORDER BY validation_status;


-- 4. Calculate total market value

SELECT
    SUM(market_value) AS total_market_value
FROM silver_positions_test;

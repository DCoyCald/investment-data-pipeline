
-- 1. Portfolio value

SELECT
    portfolio_id,
    total_positions,
    portfolio_value
FROM gold_portfolio_summary
ORDER BY portfolio_id;


-- 2. Asset allocation

SELECT
    portfolio_id,
    asset_class,
    asset_class_value,
    allocation_percentage
FROM gold_asset_allocation
ORDER BY portfolio_id, asset_class;


-- 3. Total investment value

SELECT
    SUM(market_value) AS total_investment_value
FROM gold_positions;


-- 4. Highest value positions

SELECT
    portfolio_id,
    security_name,
    market_value
FROM gold_positions
ORDER BY market_value DESC;

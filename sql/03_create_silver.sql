
CREATE TABLE IF NOT EXISTS silver_positions (
    as_of_date DATE,
    portfolio_id VARCHAR,
    security_id VARCHAR,
    security_name VARCHAR,
    asset_class VARCHAR,
    quantity DECIMAL(18, 4),
    price DECIMAL(18, 4),
    currency VARCHAR,
    market_value DECIMAL(20, 4)
);

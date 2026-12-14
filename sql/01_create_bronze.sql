
CREATE TABLE IF NOT EXISTS bronze_positions (
    as_of_date DATE,
    portfolio_id VARCHAR,
    security_id VARCHAR,
    security_name VARCHAR,
    asset_class VARCHAR,
    quantity DOUBLE,
    price DOUBLE,
    currency VARCHAR
);

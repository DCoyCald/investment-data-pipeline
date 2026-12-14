
-- Step 1: Normalize and classify incoming records

CREATE OR REPLACE TEMP TABLE classified_positions AS

WITH normalized AS (

    SELECT
        TRY_CAST(as_of_date AS DATE) AS as_of_date,
        TRIM(portfolio_id) AS portfolio_id,
        TRIM(security_id) AS security_id,
        TRIM(security_name) AS security_name,
        TRIM(asset_class) AS asset_class,
        TRY_CAST(quantity AS DECIMAL(18, 4)) AS quantity,
        TRY_CAST(price AS DECIMAL(18, 4)) AS price,
        UPPER(TRIM(currency)) AS currency,

        ROW_NUMBER() OVER (
            PARTITION BY
                as_of_date,
                TRIM(portfolio_id),
                TRIM(security_id)
            ORDER BY security_name
        ) AS row_num

    FROM bronze_positions_test
),

classified AS (

    SELECT
        *,
        CASE
            WHEN as_of_date IS NULL THEN 'INVALID_DATE'
            WHEN portfolio_id IS NULL OR portfolio_id = ''
                THEN 'MISSING_PORTFOLIO_ID'
            WHEN security_id IS NULL OR security_id = ''
                THEN 'MISSING_SECURITY_ID'
            WHEN security_name IS NULL OR security_name = ''
                THEN 'MISSING_SECURITY_NAME'
            WHEN asset_class NOT IN (
                'Equity',
                'ETF',
                'Mutual Fund',
                'Fixed Income'
            ) THEN 'INVALID_ASSET_CLASS'
            WHEN quantity IS NULL OR quantity <= 0
                THEN 'INVALID_QUANTITY'
            WHEN price IS NULL OR price <= 0
                THEN 'INVALID_PRICE'
            WHEN currency IS NULL OR currency <> 'USD'
                THEN 'INVALID_CURRENCY'
            WHEN row_num > 1 THEN 'DUPLICATE_POSITION'
            ELSE 'VALID'
        END AS validation_status

    FROM normalized
)

SELECT * FROM classified;


-- Step 2: Create the clean Silver table

CREATE OR REPLACE TABLE silver_positions_test AS

SELECT
    as_of_date,
    portfolio_id,
    security_id,
    security_name,
    asset_class,
    quantity,
    price,
    currency,
    CAST(quantity * price AS DECIMAL(20, 4)) AS market_value

FROM classified_positions

WHERE validation_status = 'VALID';


-- Step 3: Save rejected records for investigation

CREATE OR REPLACE TABLE rejected_positions_test AS

SELECT
    *,
    validation_status AS rejection_reason

FROM classified_positions

WHERE validation_status <> 'VALID';

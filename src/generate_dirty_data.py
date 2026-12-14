
import csv
from pathlib import Path


def generate_dirty_data():

    positions = [
        {
            "as_of_date": "2026-12-11",
            "portfolio_id": "PORT001",
            "security_id": "SEC001",
            "security_name": "Alpha Technology",
            "asset_class": "Equity",
            "quantity": 10,
            "price": 200.00,
            "currency": "USD",
        },
        {
            # Duplicate position
            "as_of_date": "2026-12-11",
            "portfolio_id": "PORT001",
            "security_id": "SEC001",
            "security_name": "Alpha Technology",
            "asset_class": "Equity",
            "quantity": 10,
            "price": 200.00,
            "currency": "USD",
        },
        {
            # Invalid negative quantity for this long-only exercise
            "as_of_date": "2026-12-11",
            "portfolio_id": "PORT001",
            "security_id": "SEC002",
            "security_name": "Beta Corporation",
            "asset_class": "Equity",
            "quantity": -5,
            "price": 400.00,
            "currency": "USD",
        },
        {
            # Invalid zero price
            "as_of_date": "2026-12-11",
            "portfolio_id": "PORT001",
            "security_id": "SEC003",
            "security_name": "Market Index ETF",
            "asset_class": "ETF",
            "quantity": 20,
            "price": 0,
            "currency": "USD",
        },
        {
            # Invalid asset class
            "as_of_date": "2026-12-11",
            "portfolio_id": "PORT002",
            "security_id": "SEC004",
            "security_name": "Corporate Bond A",
            "asset_class": "Crypto",
            "quantity": 10,
            "price": 100,
            "currency": "USD",
        },
        {
            # Missing security ID
            "as_of_date": "2026-12-11",
            "portfolio_id": "PORT002",
            "security_id": "",
            "security_name": "Government Bond A",
            "asset_class": "Fixed Income",
            "quantity": 30,
            "price": 100,
            "currency": "USD",
        },
        {
            # Missing currency
            "as_of_date": "2026-12-11",
            "portfolio_id": "PORT002",
            "security_id": "SEC006",
            "security_name": "Global Equity Fund",
            "asset_class": "Mutual Fund",
            "quantity": 50,
            "price": 80,
            "currency": "",
        },
        {
            # Valid position
            "as_of_date": "2026-12-11",
            "portfolio_id": "PORT002",
            "security_id": "SEC007",
            "security_name": "Government Bond B",
            "asset_class": "Fixed Income",
            "quantity": 15,
            "price": 100,
            "currency": "USD",
        },
    ]

    output_path = Path("data/raw/positions_dirty.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=positions[0].keys()
        )
        writer.writeheader()
        writer.writerows(positions)

    print(f"Generated {len(positions)} test records.")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    generate_dirty_data()

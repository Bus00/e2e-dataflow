
import pandas as pd
import random
from datetime import datetime, timedelta
import os


def main():

    print("🧪 Creating synthetic dataset...")

    # Schema
    columns = [
        "transaction_id",
        "customer_id",
        "country",
        "product_category",
        "order_date",
        "quantity",
        "unit_price",
        "payment_method"
    ]

    # Domain Lists
    countries = ["Turkey", "Germany", "UK", "USA", "Netherlands"]
    categories = ["Electronics", "Clothing", "Home", "Beauty", "Books"]
    payments = ["Credit Card", "Debit Card", "Paypal", "Bank Transfer"]

    # Config
    num_rows = 1000
    data = []

    start_date = datetime(2024, 1, 1)

    # Data Generation
    for i in range(num_rows):

        transaction_id = f"T{i}"
        customer_id = f"C{random.randint(1,200)}"

        country = random.choice(countries)
        category = random.choice(categories)
        payment_method = random.choice(payments)

        quantity = random.randint(1,5)
        unit_price = round(random.uniform(5,500), 2)

        random_days = random.randint(0,365)
        order_date = start_date + timedelta(days=random_days)

        data.append([
            transaction_id,
            customer_id,
            country,
            category,
            order_date,
            quantity,
            unit_price,
            payment_method
        ])

    # DataFrame
    df = pd.DataFrame(data, columns=columns)

    # Export
    os.makedirs("data/raw", exist_ok=True)
    df.to_excel("data/raw/raw_transactions.xlsx", index=False)

    print("✅ Synthetic dataset created: data/raw/raw_transactions.xlsx")


if __name__ == "__main__":
    main()

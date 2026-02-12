
import sys
import os
sys.path.append(os.path.dirname(__file__))
import pandas as pd
from transform3 import transform_data

def validate_data(df: pd.DataFrame) -> None:
    """
    Validate transformed dataframe.
    Raises ValueError if data quality issues are found.
    """

    print("🧪 Starting data validation...")

    # ---------------------------
    # 1️⃣ Null Check
    # ---------------------------
    if df.isnull().sum().any():
        raise ValueError("❌ Null values detected in dataset")

    # ---------------------------
    # 2️⃣ Unique transaction_id
    # ---------------------------
    if df["transaction_id"].duplicated().any():
        raise ValueError("❌ Duplicate transaction_id found")

    # ---------------------------
    # 3️⃣ Positive Values Check
    # ---------------------------
    if (df["quantity"] <= 0).any():
        raise ValueError("❌ Invalid quantity detected")

    if (df["unit_price"] <= 0).any():
        raise ValueError("❌ Invalid unit_price detected")

    if (df["revenue"] <= 0).any():
        raise ValueError("❌ Invalid revenue detected")

    print("✅ Data validation passed successfully")


# test run
if __name__ == "__main__":
    import pandas as pd
    #from transform import transform_data
    from transform3 import transform_data




    df = pd.read_excel("data/raw/raw_transactions.xlsx")
    df = transform_data(df)

    validate_data(df)

def main():
    validate_data()   # sende fonksiyon adı neyse

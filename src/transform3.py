
import pandas as pd

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Transform raw dataframe into analytics-ready format.
    """

    print("🔄 Starting transformation...")

    # kopya al (safe engineering practice)
    df = df.copy()

    # ---------------------------
    # 1️⃣ Revenue column
    # ---------------------------
    df["revenue"] = df["quantity"] * df["unit_price"]

    # ---------------------------
    # 2️⃣ Date Features
    # ---------------------------
    df["order_date"] = pd.to_datetime(df["order_date"])

    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month
    df["day"] = df["order_date"].dt.day
    df["weekday"] = df["order_date"].dt.day_name()

    # ---------------------------
    # 3️⃣ String Normalization
    # ---------------------------
    string_cols = [
        "country",
        "product_category",
        "payment_method"
    ]

    for col in string_cols:
        df[col] = df[col].astype(str).str.strip().str.lower()

    print("✅ Transformation complete")
    print(f"📊 New shape: {df.shape}")

    return df


# test run
if __name__ == "__main__":
    import pandas as pd

    df = pd.read_excel("data/raw/raw_transactions.xlsx")
    df = transform_data(df)

    print(df.head())
def main():
    transform_data()   

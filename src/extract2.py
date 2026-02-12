
import pandas as pd
from pathlib import Path


def extract_data(file_path: str) -> pd.DataFrame:
   
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"❌ File not found: {file_path}")

    print(f"Extracting data from: {file_path}")

    df = pd.read_excel(path)

    print(f"✅ Data extracted successfully")
    print(f"📊 Shape: {df.shape}")

    return df


# test run (opsiyonel)
if __name__ == "__main__":
    df = extract_data("data/raw/raw_transactions.xlsx")
    print(df.head())

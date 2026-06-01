import pandas as pd
import os

def clean_all():
    files = {
        "upi_yearly_growth": "data/upi_yearly_growth.csv",
        "app_market_share":  "data/app_market_share.csv",
        "state_wise":        "data/state_wise_adoption.csv",
        "monthly_trend":     "data/monthly_trend.csv",
        "rural_urban":       "data/rural_urban_gap.csv",
        "demonetization":    "data/demonetization_impact.csv",
    }

    for name, path in files.items():
        df = pd.read_csv(path)
        print(f"\n=== {name.upper()} ===")
        print(f"Shape: {df.shape}")
        print(f"Nulls: {df.isnull().sum().sum()}")
        print(f"Duplicates: {df.duplicated().sum()}")
        df.drop_duplicates(inplace=True)
        df.fillna(0, inplace=True)
        df.to_csv(path, index=False)
        print(f"[OK] Cleaned and saved: {path}")

    print("\n[DONE] All datasets cleaned!")

if __name__ == "__main__":
    clean_all()

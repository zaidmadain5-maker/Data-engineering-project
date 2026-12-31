"""Feature engineering for the country dataset (Milestone 2)."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/cleaned/countries_cleaned.csv"
OUTPUT = ROOT / "data/processed/countries_features.csv"


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    # Count list-like values stored as comma-separated strings in Milestone 1.
    def count_items(value):
        if pd.isna(value) or not str(value).strip():
            return 0
        return len([item for item in str(value).split(",") if item.strip()])

    data["num_official_languages"] = data["languages"].apply(count_items)
    data["num_bordering_countries"] = data["borders"].apply(count_items)
    data["num_currencies"] = data["currencies"].apply(count_items)
    data["has_capital"] = data["capital"].notna().astype(int)
    data["population_density"] = np.where(
        data["area"].gt(0), data["population"] / data["area"], np.nan
    )
    data["log_area"] = np.log1p(data["area"].clip(lower=0))
    data["area_per_border"] = data["area"] / data["num_bordering_countries"].replace(0, np.nan)
    data["area_per_border"] = data["area_per_border"].fillna(0)
    data["population_category"] = pd.cut(
        data["population"],
        bins=[-1, 1_000_000, 10_000_000, 100_000_000, np.inf],
        labels=["Very small", "Small", "Medium", "Large"],
    ).astype("string")
    return data


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(INPUT)
    engineered = build_features(df)
    engineered.to_csv(OUTPUT, index=False)
    print(f"Saved {len(engineered)} rows and {len(engineered.columns)} columns to {OUTPUT}")
    print("New features: num_official_languages, num_bordering_countries, num_currencies, has_capital, population_density, log_area, area_per_border, population_category")

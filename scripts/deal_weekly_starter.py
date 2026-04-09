from pathlib import Path
import pandas as pd

INPUT_CSV = Path("data/processed/africa_deals_12m_clean.csv")

STAGE_MAP = {
    "pre-seed": "Pre-Seed",
    "pre seed": "Pre-Seed",
    "seed": "Seed",
    "seed extension": "Seed",
    "series a": "Series A",
    "series b": "Series B",
    "series c": "Series C+",
    "series d": "Series C+",
    "series e": "Series C+",
}

def normalize_stage(value: str) -> str:
    if pd.isna(value):
        return "Unknown"
    v = str(value).strip().lower()
    return STAGE_MAP.get(v, value)

def main() -> None:
    df = pd.read_csv(INPUT_CSV)

    df["deal_date"] = pd.to_datetime(df["deal_date"], errors="coerce")
    df["amount_usd"] = pd.to_numeric(df["amount_usd"], errors="coerce")
    df["round_stage_standardized"] = df["round_stage_raw"].apply(normalize_stage)

    equity = df[df["funding_instrument"].str.lower().eq("equity")].copy()

    summary = (
        equity.groupby("round_stage_standardized", dropna=False)
        .agg(
            deals=("startup_name", "count"),
            total_funding_usd=("amount_usd", "sum"),
            median_round_usd=("amount_usd", "median"),
        )
        .reset_index()
        .sort_values("total_funding_usd", ascending=False)
    )

    print("\nEquity-only stage summary\n")
    print(summary.to_string(index=False))

if __name__ == "__main__":
    main()
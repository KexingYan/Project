import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent   # Project/
DATA_DIR = BASE_DIR / "data"

loans = pd.read_csv(DATA_DIR / "loans.csv")
country_stats = pd.read_csv(DATA_DIR / "country_stats.csv")

# 2. Pre-merge observation counts
print("Pre-merge sizes:")
print(f"loans.csv: {loans.shape[0]} observations")
print(f"country_stats.csv: {country_stats.shape[0]} observations")

# 3. Merge on country_code
merged = loans.merge(
    country_stats,
    on="country_code",
    how="inner"   # very important: only keep countries with stats
)

# 4. Post-merge observation count
print("\nPost-merge size:")
print(f"Merged dataset: {merged.shape[0]} observations")

# 5. Optional sanity checks
print("\nNumber of unique countries after merge:")
print(merged["country_code"].nunique())

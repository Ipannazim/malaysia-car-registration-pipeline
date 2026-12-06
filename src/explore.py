import pandas as pd
from config import RAW_DIR

df = pd.read_parquet(RAW_DIR / "cars_2026.parquet")

print("Rows, columns:", df.shape)
print(df.head())
print(df.dtypes)
print("Blanks per column:")
print(df.isna().sum())

# show the possible values of columns that have few different values
for col in df.columns:
    if df[col].nunique() < 40:
        print(col, "->", sorted(df[col].dropna().unique()))
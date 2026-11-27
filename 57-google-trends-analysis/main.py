"""Google Trends Analysis - reshapes pytrends-style exports, plots comparisons and rolling means."""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data", "search_trends.csv")
OUT = os.path.join(BASE, "output")
os.makedirs(OUT, exist_ok=True)

def main():
    df = pd.read_csv(DATA, parse_dates=["Month"])
    print(df.head())
    print(df.describe())
    print("Shape:", df.shape)
    print("Date range:", df["Month"].min(), "to", df["Month"].max())
    # Reshape wide -> long
    long_df = df.melt(id_vars="Month", var_name="Search Term", value_name="Interest")
    print(long_df.head(10))
    print("\nPeak interest per term:")
    for col in df.columns[1:]:
        idx = df[col].idxmax()
        print(f"  {col}: {df.loc[idx, col]} in {df.loc[idx, 'Month'].date()}")
    # Rolling means (6-month, as in the course)
    rolling = df.set_index("Month").rolling(window=6).mean()
    print("\nRolling mean (last 3 rows):")
    print(rolling.tail(3).round(1))
    # Plot 1: comparison
    plt.figure(figsize=(12, 6))
    for col in df.columns[1:]:
        plt.plot(df["Month"], df[col], label=col)
    plt.title("Google Search Interest Over Time")
    plt.xlabel("Month"); plt.ylabel("Interest (0-100)")
    plt.legend(); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "trends_comparison.png"), dpi=120); plt.close()
    # Plot 2: rolling means
    rolling.plot(figsize=(12, 6), title="6-Month Rolling Mean of Search Interest")
    plt.ylabel("Interest"); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "trends_rolling_mean.png"), dpi=120); plt.close()
    # Plot 3: Bitcoin alone (course exercise style)
    plt.figure(figsize=(12, 5))
    plt.plot(df["Month"], df["Bitcoin"], color="orange")
    plt.title("Bitcoin Search Interest")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "bitcoin_trend.png"), dpi=120); plt.close()
    print("\nSaved charts to", OUT)

if __name__ == "__main__":
    main()

"""Seaborn Regression Plot - clean dirty movie cost/revenue data, plot budget vs worldwide gross."""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "output"); os.makedirs(OUT, exist_ok=True)

def to_number(s):
    return pd.to_numeric(s.astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False), errors="coerce")

def main():
    df = pd.read_csv(os.path.join(BASE, "data", "cost_revenue_dirty.csv"))
    print("Raw shape:", df.shape); print(df.head())
    # Cleaning (course steps)
    df["Release_Date"] = pd.to_datetime(df["Release_Date"], errors="coerce")
    df = df.dropna(subset=["Release_Date"])                      # drops the 'Unknown' date row
    for col in ["USD_Production_Budget", "USD_Worldwide_Gross", "USD_Domestic_Gross"]:
        df[col] = to_number(df[col])                             # handles '$200,000,000' style values
    df = df.drop_duplicates(subset=["Movie_Title"])              # removes the duplicate entry
    df = df[(df["USD_Production_Budget"] > 0) & (df["USD_Worldwide_Gross"] > 0)]
    print("Clean shape:", df.shape)
    print(df[["Movie_Title", "USD_Production_Budget", "USD_Worldwide_Gross"]].to_string(index=False))
    print("\nCorrelation budget vs worldwide gross:", round(df["USD_Production_Budget"].corr(df["USD_Worldwide_Gross"]), 3))
    # Regression plot (course style)
    sns.set_style("darkgrid")
    plt.figure(figsize=(10, 6))
    sns.regplot(data=df, x="USD_Production_Budget", y="USD_Worldwide_Gross",
                scatter_kws={"alpha": 0.6}, line_kws={"color": "red"})
    plt.title("Movie Production Budget vs Worldwide Gross Revenue")
    plt.xlabel("Production Budget (USD)"); plt.ylabel("Worldwide Gross (USD)")
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "budget_vs_gross_regression.png"), dpi=120); plt.close()
    # Domestic-only regression for comparison
    plt.figure(figsize=(10, 6))
    sns.regplot(data=df, x="USD_Production_Budget", y="USD_Domestic_Gross",
                scatter_kws={"alpha": 0.6, "color": "seagreen"})
    plt.title("Movie Production Budget vs Domestic Gross Revenue")
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "budget_vs_domestic_regression.png"), dpi=120); plt.close()
    print("\nSaved regression plots to", OUT)

if __name__ == "__main__":
    main()

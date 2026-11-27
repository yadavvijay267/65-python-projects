"""Android App Store Analysis - the course cleaning pipeline + category charts."""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "output"); os.makedirs(OUT, exist_ok=True)

def main():
    df = pd.read_csv(os.path.join(BASE, "data", "apps.csv"))
    print("Raw shape:", df.shape)
    print(df.head())
    # Cleaning (course steps)
    df = df.drop_duplicates()
    print("After drop_duplicates:", df.shape)
    df = df.dropna(subset=["Rating"])
    print("After dropna(Rating):", df.shape)
    df["Reviews"] = pd.to_numeric(df["Reviews"], errors="coerce")
    df["Installs"] = df["Installs"].astype(str).str.replace(",", "").str.replace("+", "")
    df["Installs"] = pd.to_numeric(df["Installs"], errors="coerce")
    df["Price"] = df["Price"].astype(str).str.replace("$", "", regex=False)
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    print(df.dtypes)
    print("\nFree vs Paid:")
    print(df["Type"].value_counts())
    print("\nAverage rating:", round(df["Rating"].mean(), 2))
    # Groupby category
    by_cat = df.groupby("Category").agg(apps=("App", "count"), avg_rating=("Rating", "mean"),
                                        total_installs=("Installs", "sum")).sort_values("apps", ascending=False)
    print("\nBy category:")
    print(by_cat.round(2))
    by_cat.to_csv(os.path.join(OUT, "category_summary.csv"))
    # Charts
    by_cat["apps"].plot(kind="barh", title="Number of Apps per Category", figsize=(9, 6))
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "apps_per_category.png"), dpi=120); plt.close()
    by_cat["avg_rating"].plot(kind="bar", title="Average Rating per Category", figsize=(9, 5), color="seagreen")
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "avg_rating_per_category.png"), dpi=120); plt.close()
    df["Type"].value_counts().plot(kind="pie", autopct="%1.1f%%", title="Free vs Paid Apps", ylabel="", figsize=(6, 6))
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "free_vs_paid.png"), dpi=120); plt.close()
    paid = df[df["Type"] == "Paid"]
    if not paid.empty:
        print("\nMost expensive paid apps:")
        print(paid.nlargest(5, "Price")[["App", "Price", "Rating"]].to_string(index=False))
    print("\nSaved charts and category_summary.csv to", OUT)

if __name__ == "__main__":
    main()

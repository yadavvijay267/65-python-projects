"""Handwashing Analysis - Semmelweis data: deaths before/after handwashing at Vienna General Hospital."""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "output"); os.makedirs(OUT, exist_ok=True)
HANDWASHING_START = pd.Timestamp("1847-06-01")

def main():
    df = pd.read_csv(os.path.join(BASE, "data", "monthly_deaths.csv"), parse_dates=["date"])
    print(df.head())
    # Proportion of deaths at each clinic
    df["proportion_1"] = df["deaths_1"] / df["births"]
    df["proportion_2"] = df["deaths_2"] / df["births"]
    print("\nAverage proportion of deaths, Clinic 1:", round(df["proportion_1"].mean(), 4))
    print("Average proportion of deaths, Clinic 2:", round(df["proportion_2"].mean(), 4))
    # Before / after handwashing (Clinic 1)
    df["handwashing"] = df["date"] >= HANDWASHING_START
    before = df[~df["handwashing"]]; after = df[df["handwashing"]]
    print("\nClinic 1 before handwashing: avg monthly deaths =", round(before["deaths_1"].mean(), 1),
          "| proportion =", round(before["proportion_1"].mean(), 4))
    print("Clinic 1 after handwashing:  avg monthly deaths =", round(after["deaths_1"].mean(), 1),
          "| proportion =", round(after["proportion_1"].mean(), 4))
    reduction = before["proportion_1"].mean() - after["proportion_1"].mean()
    print(f"Drop in death proportion at Clinic 1: {reduction:.4f} "
          f"({reduction / before['proportion_1'].mean() * 100:.1f}% relative reduction)")
    print("Estimated lives saved per month at Clinic 1:", round(reduction * df["births"].mean(), 1))
    # Plots
    plt.figure(figsize=(12, 6))
    plt.plot(df["date"], df["proportion_1"], label="Clinic 1")
    plt.plot(df["date"], df["proportion_2"], label="Clinic 2")
    plt.axvline(HANDWASHING_START, color="red", linestyle="--", label="Handwashing introduced")
    plt.title("Proportion of Deaths by Clinic"); plt.ylabel("Proportion of births ending in death")
    plt.legend(); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "deaths_proportion_by_clinic.png"), dpi=120); plt.close()
    plt.figure(figsize=(12, 5))
    plt.plot(df["date"], df["deaths_1"], label="Deaths - Clinic 1")
    plt.plot(df["date"], df["births"], label="Births", alpha=0.6)
    plt.axvline(HANDWASHING_START, color="red", linestyle="--")
    plt.title("Births and Deaths at Clinic 1"); plt.legend(); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "births_and_deaths_clinic1.png"), dpi=120); plt.close()
    print("\nSaved charts to", OUT)

if __name__ == "__main__":
    main()

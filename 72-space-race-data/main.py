"""Space Race Data — pandas + matplotlib analysis of space launches.

Follows the course analysis: parse ISO dates, count launches per
organisation, and plot launches per year and per organisation.
Charts are saved as PNG files so the script runs headless.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_data(path="Space_Corrected.csv"):
    df = pd.read_csv(path)
    # Course step: parse the Date column (ISO format) to datetime
    df["Date"] = pd.to_datetime(df["Date"], format="ISO8601", errors="coerce")
    df = df.dropna(subset=["Date"])
    df["Year"] = df["Date"].dt.year
    return df


def main():
    df = load_data()
    print(f"Rows: {len(df)}")
    print(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"Unique organisations: {df['Organisation'].nunique()}")
    print(f"Unique locations: {df['Location'].nunique()}")

    print("\nLaunches per organisation:")
    per_org = df["Organisation"].value_counts()
    print(per_org)

    print("\nLaunches per year:")
    per_year = df.groupby("Year").size()
    print(per_year)

    print("\nMission status counts:")
    print(df["Status Mission"].value_counts())
    success_rate = (df["Status Mission"] == "Success").mean() * 100
    print(f"\nOverall mission success rate: {success_rate:.1f}%")

    # Launches per year
    plt.figure(figsize=(10, 5))
    per_year.plot(kind="line", marker="o")
    plt.title("Space Launches per Year")
    plt.xlabel("Year")
    plt.ylabel("Launches")
    plt.tight_layout()
    plt.savefig("launches_per_year.png")
    print("Saved launches_per_year.png")

    # Launches per organisation
    plt.figure(figsize=(10, 5))
    per_org.plot(kind="bar", color="steelblue")
    plt.title("Launches per Organisation")
    plt.xlabel("Organisation")
    plt.ylabel("Launches")
    plt.tight_layout()
    plt.savefig("launches_per_organisation.png")
    print("Saved launches_per_organisation.png")


if __name__ == "__main__":
    main()

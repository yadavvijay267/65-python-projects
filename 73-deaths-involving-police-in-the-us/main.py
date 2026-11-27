"""Deaths Involving Police in the US — pandas + plotly/seaborn analysis.

NOTE: The included CSVs are SMALL SAMPLES for learning, in the course
format. See README for the full dataset sources. Charts are saved as
files (PNG/HTML) so the script runs headless.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns


def load_deaths(path="deaths_by_police_us.csv"):
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
    df["Race"] = df["Race"].fillna("Unknown")
    df["Gender"] = df["Gender"].fillna("Unknown")
    return df


def main():
    df = load_deaths()
    print(f"Sample rows: {len(df)}")
    print(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")

    print("\nDeaths by race:")
    print(df["Race"].value_counts())
    print("\nDeaths by gender:")
    print(df["Gender"].value_counts())
    print("\nSigns of mental illness:")
    print(df["Signs of Mental Illness"].value_counts())
    print("\nBody camera present:")
    print(df["Body Camera"].value_counts())
    print("\nThreat level:")
    print(df["Threat Level"].value_counts())
    print(f"\nMedian age: {df['Age'].median()}")

    # Race breakdown chart (seaborn/matplotlib)
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x="Race", order=df["Race"].value_counts().index, palette="viridis")
    plt.title("Deaths Involving Police by Race (SAMPLE data)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig("deaths_by_race.png")
    print("Saved deaths_by_race.png")

    # Gender chart
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x="Gender", palette="Set2")
    plt.title("Deaths Involving Police by Gender (SAMPLE data)")
    plt.tight_layout()
    plt.savefig("deaths_by_gender.png")
    print("Saved deaths_by_gender.png")

    # Optional second dataset: race and poverty by state
    try:
        rp = pd.read_csv("race_and_poverty_by_state.csv")
        print("\nRace and poverty by state (sample):")
        print(rp.head(10).to_string(index=False))
        plt.figure(figsize=(8, 5))
        plt.scatter(rp["Percent Black"], rp["Poverty Rate"], s=80)
        for _, row in rp.iterrows():
            plt.annotate(row["State"], (row["Percent Black"], row["Poverty Rate"]), fontsize=8)
        plt.xlabel("Percent Black (%)")
        plt.ylabel("Poverty Rate (%)")
        plt.title("Poverty Rate vs Percent Black by State (SAMPLE data)")
        plt.tight_layout()
        plt.savefig("poverty_vs_race_by_state.png")
        print("Saved poverty_vs_race_by_state.png")
    except FileNotFoundError:
        print("race_and_poverty_by_state.csv not found — skipping that chart.")

    # Plotly interactive chart (saved as HTML, no display needed)
    try:
        import plotly.express as px
        counts = df["Race"].value_counts().reset_index()
        counts.columns = ["Race", "Count"]
        fig = px.bar(counts, x="Race", y="Count",
                     title="Deaths Involving Police by Race (SAMPLE data)")
        fig.write_html("deaths_by_race_plotly.html")
        print("Saved deaths_by_race_plotly.html")
    except ImportError:
        print("plotly not installed — skipping interactive chart.")


if __name__ == "__main__":
    main()

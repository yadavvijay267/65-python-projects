"""House Prices Analysis - EDA + LinearRegression on the Boston housing dataset (course format)."""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "output"); os.makedirs(OUT, exist_ok=True)

def main():
    df = pd.read_csv(os.path.join(BASE, "data", "boston.csv"))
    print(df.head()); print("\nShape:", df.shape)
    print("\nNull values:\n", df.isnull().sum().to_string())
    print("\nDescribe:\n", df.describe().round(2).to_string())
    print("\nCorrelation with PRICE:")
    print(df.corr(numeric_only=True)["PRICE"].sort_values(ascending=False).round(3).to_string())
    # EDA charts
    plt.figure(figsize=(8, 5)); sns.histplot(df["PRICE"], kde=True)
    plt.title("Distribution of House Prices (PRICE, in $1000s)"); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "price_distribution.png"), dpi=120); plt.close()
    plt.figure(figsize=(8, 5)); sns.regplot(data=df, x="RM", y="PRICE")
    plt.title("Average Rooms (RM) vs Price"); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "rm_vs_price.png"), dpi=120); plt.close()
    plt.figure(figsize=(8, 5)); sns.regplot(data=df, x="LSTAT", y="PRICE")
    plt.title("Lower-Status Population % (LSTAT) vs Price"); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "lstat_vs_price.png"), dpi=120); plt.close()
    sns.pairplot(df[["RM", "LSTAT", "PTRATIO", "PRICE"]], kind="reg", height=2.2)
    plt.savefig(os.path.join(OUT, "pairplot.png"), dpi=120); plt.close()
    # Model
    X = df.drop(columns=["PRICE"]); y = df["PRICE"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LinearRegression(); model.fit(X_train, y_train)
    preds = model.predict(X_test)
    print("\nTrain score (R^2):", round(model.score(X_train, y_train), 3))
    print("Test score (R^2):", round(model.score(X_test, y_test), 3))
    print("Test RMSE:", round(mean_squared_error(y_test, preds) ** 0.5, 3))
    print("Test R^2 (metrics):", round(r2_score(y_test, preds), 3))
    coef = pd.Series(model.coef_, index=X.columns).sort_values(key=abs, ascending=False)
    print("\nCoefficients (largest first):\n", coef.round(3).to_string())
    print("Intercept:", round(model.intercept_, 3))
    print("\nSaved charts to", OUT)

if __name__ == "__main__":
    main()

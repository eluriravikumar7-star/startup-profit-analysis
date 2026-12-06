"""PRDA-01 Profit Analysis.

Regression analysis of how R&D, Administration and Marketing spend affect
startup profit, plus profit predictions for two given inputs.

Run:  python profit_analysis.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "startup_data.csv"
IMAGES = ROOT / "images"

SPEND_COLS = ["RD_Spend", "Administration", "Marketing_Spend"]

# The two input rows from the project brief (no State given)
NEW_INPUTS = pd.DataFrame({
    "RD_Spend": [21892.92, 23940.93],
    "Administration": [81910.77, 96489.63],
    "Marketing_Spend": [164270.7, 137001.1],
})


def load_data(path: Path = DATA) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    print(f"Shape: {df.shape}")
    print("Missing values:", int(df.isnull().sum().sum()))
    print("Duplicate rows:", int(df.duplicated().sum()))
    print(df["State"].value_counts().to_string(), "\n")
    return df


def explore(df: pd.DataFrame) -> None:
    print(df.describe().round(2).to_string(), "\n")
    print("Correlation with Profit:")
    print(df[SPEND_COLS + ["Profit"]].corr()["Profit"].round(3).to_string(), "\n")


def fit_full_model(df: pd.DataFrame):
    """OLS with State one-hot encoded (California is the base state)."""
    X = pd.get_dummies(df.drop(columns="Profit"), columns=["State"], drop_first=True, dtype=int)
    model = sm.OLS(df["Profit"], sm.add_constant(X)).fit()
    print(model.summary(), "\n")
    return model


def predict_profit(df: pd.DataFrame) -> np.ndarray:
    """Model on the three spend columns only, since the inputs have no State."""
    lr = LinearRegression().fit(df[SPEND_COLS], df["Profit"])
    print("R-squared (spend-only model):", round(lr.score(df[SPEND_COLS], df["Profit"]), 4))
    print("Coefficients:", dict(zip(SPEND_COLS, lr.coef_.round(4))), "intercept:", round(lr.intercept_, 2))
    preds = lr.predict(NEW_INPUTS)
    for i, p in enumerate(preds, 1):
        print(f"Predicted profit for input {i}: {p:,.2f}")
    return preds


def save_scatter_plots(df: pd.DataFrame) -> None:
    IMAGES.mkdir(exist_ok=True)
    for col, name in [("RD_Spend", "rd_vs_profit"), ("Marketing_Spend", "marketing_vs_profit"),
                      ("Administration", "administration_vs_profit")]:
        d = df.sort_values(col)
        slope, intercept = np.polyfit(d[col], d["Profit"], 1)
        fig, ax = plt.subplots(figsize=(6.4, 4))
        ax.scatter(d[col], d["Profit"], color="#2E6DA4", s=28, alpha=0.85)
        ax.plot(d[col], slope * d[col] + intercept, color="#F2A33A", lw=2)
        ax.set_xlabel(col)
        ax.set_ylabel("Profit")
        ax.set_title(f"{col} vs Profit")
        ax.grid(alpha=0.25)
        fig.tight_layout()
        fig.savefig(IMAGES / f"{name}.png", dpi=200)
        plt.close(fig)
    print("Saved scatter plots to", IMAGES)


def main() -> None:
    df = load_data()
    explore(df)
    fit_full_model(df)
    predict_profit(df)
    save_scatter_plots(df)


if __name__ == "__main__":
    main()

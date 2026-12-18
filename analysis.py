"""
Restaurant Tips Analysis
------------------------
Loads the tips dataset (244 bills) and prints basic statistics:
totals, tip rate, and tips broken down by day, meal time, gender,
smoker status and party size.

Run:
    pip install pandas
    python analysis.py
"""

import pandas as pd


def load_data(path: str = "tips.csv") -> pd.DataFrame:
    """Load the dataset and add a tip-rate column."""
    df = pd.read_csv(path)
    df["tip_rate"] = df["tip"] / df["total_bill"] * 100
    return df


def party_size(size: int) -> str:
    if size <= 2:
        return "1-2 people"
    if size <= 4:
        return "3-4 people"
    return "5+ people"


def summarize(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Total tips, average tip and overall tip rate (%) grouped by a column."""
    grouped = df.groupby(column).agg(
        bills=("tip", "count"),
        total_bills=("total_bill", "sum"),
        total_tips=("tip", "sum"),
        avg_tip=("tip", "mean"),
    )
    grouped["tip_rate_pct"] = grouped["total_tips"] / grouped["total_bills"] * 100
    return grouped[["bills", "total_tips", "avg_tip", "tip_rate_pct"]].round(2)


def main() -> None:
    df = load_data()
    df["party_size"] = df["size"].apply(party_size)

    total_bills = df["total_bill"].sum()
    total_tips = df["tip"].sum()

    print(f"Total bills : ${total_bills:,.2f}")
    print(f"Total tips  : ${total_tips:,.2f}")
    print(f"Tip rate    : {total_tips / total_bills * 100:.1f}%")
    print(f"Average tip : ${df['tip'].mean():.2f}\n")

    for col in ["day", "time", "sex", "smoker", "party_size"]:
        print(f"--- Tips by {col} ---")
        print(summarize(df, col), "\n")


if __name__ == "__main__":
    main()

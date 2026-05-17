from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "customers.csv"
OUTPUT_DIR = ROOT / "outputs"


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = pd.read_csv(DATA_PATH)
    df["risk_score"] = (
        df["support_tickets"] * 12
        + df["last_login_days"] * 2
        + (100 - df["feature_usage"])
        - df["months_active"]
    ).clip(lower=0)
    df["risk_band"] = pd.cut(
        df["risk_score"],
        bins=[-1, 60, 110, 999],
        labels=["Low", "Medium", "High"],
    )

    churn_by_plan = (
        df.groupby("plan")["churned"]
        .mean()
        .mul(100)
        .round(1)
        .reset_index(name="churn_rate_percent")
    )
    retention_queue = df.sort_values("risk_score", ascending=False)[
        ["customer_id", "plan", "risk_score", "risk_band", "support_tickets", "last_login_days"]
    ]

    churn_by_plan.to_csv(OUTPUT_DIR / "churn_by_plan.csv", index=False)
    retention_queue.to_csv(OUTPUT_DIR / "retention_queue.csv", index=False)

    print("Churn rate by plan")
    print(churn_by_plan.to_string(index=False))
    print("\nTop retention priorities")
    print(retention_queue.head(5).to_string(index=False))


if __name__ == "__main__":
    main()

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

# 1. Load & clean data
df = pd.read_csv(os.path.join("data", "WA_Fn-UseC_-Telco-Customer-Churn.csv"))
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"].astype(str).str.strip(), errors="coerce")
df = df.dropna(subset=["TotalCharges"]).copy()

df["Churn_flag"] = np.where(df["Churn"] == "Yes", 1, 0)
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[0, 6, 12, 24, 48, 72],
    labels=["0–6m", "7–12m", "13–24m", "25–48m", "49–72m"],
    include_lowest=True,
)

# 2. Key KPIs
print(f"Customers: {len(df)}")
print(f"Overall Churn: {df['Churn_flag'].mean() * 100:.2f}%")
print(f"Lost MRR: {df.loc[df['Churn_flag'] == 1, 'MonthlyCharges'].sum():,.2f} USD")

# 3. Group, save CSV & plot
def analyze_and_plot(col, title, filename, color):
    summary = (
        df.groupby(col, observed=False)
        .agg(
            customers=("customerID", "count"),
            churn_pct=("Churn_flag", lambda s: round(s.mean() * 100, 2)),
        )
        .reset_index()
    )
    summary.to_csv(os.path.join("outputs", f"{filename}.csv"), index=False)

    plt.figure(figsize=(8, 4.5))
    bars = plt.bar(summary[col].astype(str), summary["churn_pct"], color=color)
    plt.title(title, fontsize=13, fontweight="bold")
    plt.ylabel("Churn (%)")
    plt.ylim(0, summary["churn_pct"].max() * 1.2)
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, h + 1, f"{h:.1f}%", ha="center", fontweight="bold")

    plt.tight_layout()
    plt.savefig(os.path.join("outputs", f"{filename}.png"), dpi=150)
    plt.close()

analyze_and_plot("TenureGroup", "Churn (%) by Customer Tenure", "churn_tenure", "#8B3A62")
analyze_and_plot("Contract", "Churn (%) by Contract Type", "churn_contract", "#5B7B7A")
analyze_and_plot("PaymentMethod", "Churn (%) by Payment Method", "churn_payment", "#6B5B95")

# 4. Export high-risk segment
high_risk = df.loc[
    (df["Contract"] == "Month-to-month")
    & (df["tenure"] <= 12)
    & (df["MonthlyCharges"] > df["MonthlyCharges"].median()),
    ["customerID", "tenure", "MonthlyCharges", "PaymentMethod", "Churn"],
]
high_risk.to_csv(os.path.join("outputs", "high_risk_customers.csv"), index=False)
print(f"High-risk customers saved: {len(high_risk)}")
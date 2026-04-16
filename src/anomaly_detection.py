
import numpy as np
import pandas as pd

def build_account_risk_metrics(accounts_df: pd.DataFrame, transactions_df: pd.DataFrame) -> pd.DataFrame:
    account_metrics = (
        transactions_df.groupby("account_id", as_index=False)
        .agg(
            total_revenue=("gross_amount", "sum"),
            total_expense=("expense_amount", "sum"),
            total_net=("net_amount", "sum"),
            transaction_count=("transaction_id", "count"),
            avg_transaction_value=("gross_amount", "mean")
        )
    )
    merged = account_metrics.merge(accounts_df, on="account_id", how="left")
    revenue_mean = merged["total_revenue"].mean()
    revenue_std = merged["total_revenue"].std(ddof=0)
    transaction_mean = merged["avg_transaction_value"].mean()
    transaction_std = merged["avg_transaction_value"].std(ddof=0)
    net_mean = merged["total_net"].mean()
    net_std = merged["total_net"].std(ddof=0)
    merged["revenue_zscore"] = np.where(revenue_std == 0, 0, (merged["total_revenue"] - revenue_mean) / revenue_std)
    merged["transaction_zscore"] = np.where(transaction_std == 0, 0, (merged["avg_transaction_value"] - transaction_mean) / transaction_std)
    merged["net_zscore"] = np.where(net_std == 0, 0, (merged["total_net"] - net_mean) / net_std)
    merged["risk_score"] = (
        np.abs(merged["transaction_zscore"]) * 18
        + np.abs(merged["revenue_zscore"]) * 14
        + np.where(merged["delinquency_days"] >= 30, 20, 0)
        + np.where(merged["utilization_rate"] >= 0.85, 15, 0)
        + np.where(merged["days_since_last_activity"] >= 25, 10, 0)
        + np.where(merged["total_net"] < 0, 12, 0)
        + np.where(merged["status"].isin(["Watchlist", "Delayed"]), 14, 0)
    ).round(2)
    conditions = [merged["risk_score"] >= 65, merged["risk_score"] >= 40]
    labels = ["High", "Medium"]
    merged["risk_band"] = np.select(conditions, labels, default="Low")
    reasons = []
    for _, row in merged.iterrows():
        note = []
        if row["delinquency_days"] >= 30:
            note.append("High delinquency")
        if row["utilization_rate"] >= 0.85:
            note.append("High utilization")
        if row["days_since_last_activity"] >= 25:
            note.append("Low recent activity")
        if abs(row["transaction_zscore"]) >= 2:
            note.append("Unusual transaction pattern")
        if row["total_net"] < 0:
            note.append("Negative net contribution")
        if row["status"] in ["Watchlist", "Delayed"]:
            note.append("Account requires review")
        reasons.append(", ".join(note) if note else "Normal account behavior")
    merged["alert_reason"] = reasons
    return merged.sort_values(["risk_score", "delinquency_days"], ascending=[False, False]).reset_index(drop=True)

def build_anomaly_distribution(account_risk_df: pd.DataFrame) -> pd.DataFrame:
    return (
        account_risk_df.groupby("risk_band", as_index=False)
        .agg(account_count=("account_id", "count"))
        .sort_values("account_count", ascending=False)
    )

def build_branch_performance(account_risk_df: pd.DataFrame) -> pd.DataFrame:
    return (
        account_risk_df.groupby("branch", as_index=False)
        .agg(
            total_revenue=("total_revenue", "sum"),
            total_net=("total_net", "sum"),
            avg_risk_score=("risk_score", "mean"),
            high_risk_accounts=("risk_band", lambda values: int((values == "High").sum()))
        )
        .sort_values("avg_risk_score", ascending=False)
    )

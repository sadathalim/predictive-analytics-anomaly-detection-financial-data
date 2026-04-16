
import json
import pandas as pd
from config import DASHBOARD_DATA_DIR

def _write_json(file_name: str, payload):
    with open(DASHBOARD_DATA_DIR / file_name, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2, default=str)

def build_dashboard_payloads(monthly_forecast: pd.DataFrame, account_risk: pd.DataFrame, anomaly_distribution: pd.DataFrame, branch_performance: pd.DataFrame, quality_df: pd.DataFrame):
    summary = {
        "total_revenue": round(float(account_risk["total_revenue"].sum()), 2),
        "total_expense": round(float(account_risk["total_expense"].sum()), 2),
        "net_contribution": round(float(account_risk["total_net"].sum()), 2),
        "anomaly_count": int((account_risk["risk_band"] != "Low").sum()),
        "high_risk_count": int((account_risk["risk_band"] == "High").sum()),
        "account_count": int(account_risk["account_id"].nunique())
    }
    high_risk = account_risk.loc[account_risk["risk_band"] == "High", [
        "account_id", "customer_name", "branch", "segment", "risk_score", "delinquency_days", "utilization_rate", "alert_reason"
    ]].head(20)
    _write_json("summary.json", summary)
    _write_json("monthly_forecast.json", monthly_forecast.to_dict(orient="records"))
    _write_json("anomaly_distribution.json", anomaly_distribution.to_dict(orient="records"))
    _write_json("branch_performance.json", branch_performance.round(2).to_dict(orient="records"))
    _write_json("high_risk_accounts.json", high_risk.round(2).to_dict(orient="records"))
    _write_json("data_quality.json", quality_df.to_dict(orient="records"))

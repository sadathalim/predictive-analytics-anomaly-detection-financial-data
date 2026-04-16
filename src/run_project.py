
from pathlib import Path
from config import RAW_DIR, OUTPUT_DIR, PROCESSED_DIR
from generate_sample_data import create_sample_data
from etl_pipeline import run_etl
from predictive_analytics import build_forecast
from anomaly_detection import build_account_risk_metrics, build_anomaly_distribution, build_branch_performance
from dashboard_builder import build_dashboard_payloads
from launch_dashboard import start_dashboard_server

def ensure_raw_data():
    required_files = [RAW_DIR / "accounts.csv", RAW_DIR / "transactions.csv"]
    if not all(path.exists() for path in required_files):
        create_sample_data()

def save_outputs(monthly_forecast, account_risk, branch_performance):
    monthly_forecast.to_csv(OUTPUT_DIR / "monthly_forecast.csv", index=False)
    account_risk.to_csv(OUTPUT_DIR / "anomaly_report.csv", index=False)
    branch_performance.to_csv(OUTPUT_DIR / "branch_performance.csv", index=False)
    dashboard_master = account_risk.merge(
        branch_performance[["branch", "avg_risk_score", "high_risk_accounts"]],
        on="branch",
        how="left"
    )
    dashboard_master.to_csv(OUTPUT_DIR / "dashboard_master.csv", index=False)
    account_risk.to_csv(PROCESSED_DIR / "account_risk_metrics.csv", index=False)

def run_project():
    ensure_raw_data()
    accounts_df, transactions_df, monthly_df, quality_df = run_etl()
    monthly_forecast = build_forecast(monthly_df)
    account_risk = build_account_risk_metrics(accounts_df, transactions_df)
    anomaly_distribution = build_anomaly_distribution(account_risk)
    branch_performance = build_branch_performance(account_risk)
    save_outputs(monthly_forecast, account_risk, branch_performance)
    build_dashboard_payloads(monthly_forecast, account_risk, anomaly_distribution, branch_performance, quality_df)
    print("Predictive analytics and anomaly detection outputs created successfully.")
    start_dashboard_server()

if __name__ == "__main__":
    run_project()

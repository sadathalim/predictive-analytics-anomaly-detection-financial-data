
import pandas as pd
from config import RAW_DIR, PROCESSED_DIR
from data_quality import run_quality_checks

def read_raw_data():
    accounts = pd.read_csv(RAW_DIR / "accounts.csv")
    transactions = pd.read_csv(RAW_DIR / "transactions.csv")
    return accounts, transactions

def clean_data(accounts_df: pd.DataFrame, transactions_df: pd.DataFrame):
    accounts = accounts_df.copy()
    transactions = transactions_df.copy()
    accounts["status"] = accounts["status"].fillna("Active")
    accounts["segment"] = accounts["segment"].fillna("Retail")
    accounts["branch"] = accounts["branch"].fillna("Unknown")
    transactions["transaction_date"] = pd.to_datetime(transactions["transaction_date"])
    transactions["branch"] = transactions["branch"].fillna("Unknown")
    transactions["segment"] = transactions["segment"].fillna("Retail")
    transactions["gross_amount"] = transactions["gross_amount"].clip(lower=0)
    transactions["expense_amount"] = transactions["expense_amount"].clip(lower=0)
    transactions["net_amount"] = transactions["gross_amount"] - transactions["expense_amount"]
    return accounts, transactions

def build_monthly_metrics(transactions_df: pd.DataFrame):
    monthly = transactions_df.copy()
    monthly["year_month"] = monthly["transaction_date"].dt.to_period("M").astype(str)
    summary = (
        monthly.groupby(["year_month", "branch", "segment"], as_index=False)
        .agg(
            total_revenue=("gross_amount", "sum"),
            total_expense=("expense_amount", "sum"),
            net_contribution=("net_amount", "sum"),
            transaction_count=("transaction_id", "count")
        )
    )
    return summary

def save_processed_outputs(transactions_df: pd.DataFrame, monthly_df: pd.DataFrame, quality_df: pd.DataFrame):
    transactions_df.to_csv(PROCESSED_DIR / "cleaned_transactions.csv", index=False)
    monthly_df.to_csv(PROCESSED_DIR / "monthly_metrics.csv", index=False)
    quality_df.to_csv(PROCESSED_DIR / "data_quality_checks.csv", index=False)

def run_etl():
    accounts, transactions = read_raw_data()
    accounts_clean, transactions_clean = clean_data(accounts, transactions)
    quality = run_quality_checks(accounts_clean, transactions_clean)
    monthly_metrics = build_monthly_metrics(transactions_clean)
    save_processed_outputs(transactions_clean, monthly_metrics, quality)
    return accounts_clean, transactions_clean, monthly_metrics, quality

if __name__ == "__main__":
    run_etl()

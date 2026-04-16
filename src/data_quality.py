
import pandas as pd

def run_quality_checks(accounts_df: pd.DataFrame, transactions_df: pd.DataFrame) -> pd.DataFrame:
    checks = []
    checks.append({"check_name": "Accounts missing values", "issue_count": int(accounts_df.isna().sum().sum()), "status": "Pass" if int(accounts_df.isna().sum().sum()) == 0 else "Review"})
    checks.append({"check_name": "Transactions missing values", "issue_count": int(transactions_df.isna().sum().sum()), "status": "Pass" if int(transactions_df.isna().sum().sum()) == 0 else "Review"})
    checks.append({"check_name": "Duplicate account ids", "issue_count": int(accounts_df["account_id"].duplicated().sum()), "status": "Pass" if int(accounts_df["account_id"].duplicated().sum()) == 0 else "Review"})
    checks.append({"check_name": "Duplicate transaction ids", "issue_count": int(transactions_df["transaction_id"].duplicated().sum()), "status": "Pass" if int(transactions_df["transaction_id"].duplicated().sum()) == 0 else "Review"})
    checks.append({"check_name": "Negative gross amount", "issue_count": int((transactions_df["gross_amount"] < 0).sum()), "status": "Pass" if int((transactions_df["gross_amount"] < 0).sum()) == 0 else "Review"})
    checks.append({"check_name": "Missing account link in transactions", "issue_count": int(transactions_df["account_id"].isna().sum()), "status": "Pass" if int(transactions_df["account_id"].isna().sum()) == 0 else "Review"})
    return pd.DataFrame(checks)

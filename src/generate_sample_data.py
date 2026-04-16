
import random
from datetime import datetime, timedelta
import pandas as pd
from config import RAW_DIR

BRANCHES = ["New York", "Dallas", "Charlotte", "Atlanta", "Chicago"]
SEGMENTS = ["Retail", "Commercial", "Corporate", "SME"]
STATUSES = ["Active", "Watchlist", "Delayed", "Stable"]

def create_accounts(total_accounts=220, seed=42):
    random.seed(seed)
    rows = []
    for number in range(1, total_accounts + 1):
        segment = random.choices(SEGMENTS, weights=[35, 25, 20, 20], k=1)[0]
        branch = random.choice(BRANCHES)
        status = random.choices(STATUSES, weights=[55, 15, 10, 20], k=1)[0]
        balance = round(random.uniform(4000, 250000), 2)
        credit_limit = round(balance * random.uniform(1.1, 1.8), 2)
        utilization = round(balance / credit_limit, 4)
        delinquency_days = random.choices([0, 5, 15, 30, 45, 60], weights=[60, 12, 10, 8, 6, 4], k=1)[0]
        last_activity_gap = random.randint(1, 40)
        rows.append({
            "account_id": f"ACC{number:04d}",
            "customer_name": f"Customer {number}",
            "branch": branch,
            "segment": segment,
            "status": status,
            "current_balance": balance,
            "credit_limit": credit_limit,
            "utilization_rate": utilization,
            "delinquency_days": delinquency_days,
            "days_since_last_activity": last_activity_gap
        })
    return pd.DataFrame(rows)

def create_transactions(accounts_df, months=18, seed=101):
    random.seed(seed)
    rows = []
    start_date = datetime(2024, 1, 1)
    transaction_id = 1
    for _, account in accounts_df.iterrows():
        base_revenue = random.uniform(1500, 12000)
        base_expense = random.uniform(600, 5000)
        volatility = random.uniform(0.08, 0.35)
        for month_offset in range(months):
            current_month = start_date + timedelta(days=30 * month_offset)
            monthly_growth = 1 + (month_offset * random.uniform(0.003, 0.02))
            revenue = base_revenue * monthly_growth * random.uniform(1 - volatility, 1 + volatility)
            expense = base_expense * monthly_growth * random.uniform(1 - volatility, 1 + volatility)
            transaction_count = random.randint(8, 30)
            if random.random() < 0.08:
                revenue *= random.uniform(1.8, 3.8)
            if account["delinquency_days"] >= 30 and random.random() < 0.3:
                expense *= random.uniform(1.2, 1.8)
            for _ in range(transaction_count):
                amount = revenue / transaction_count * random.uniform(0.6, 1.5)
                fee = expense / transaction_count * random.uniform(0.6, 1.4)
                rows.append({
                    "transaction_id": f"TXN{transaction_id:07d}",
                    "account_id": account["account_id"],
                    "branch": account["branch"],
                    "segment": account["segment"],
                    "transaction_date": (current_month + timedelta(days=random.randint(0, 27))).strftime("%Y-%m-%d"),
                    "gross_amount": round(amount, 2),
                    "expense_amount": round(fee, 2),
                    "net_amount": round(amount - fee, 2),
                    "transaction_type": random.choice(["Payment", "Transfer", "Charge", "Adjustment"])
                })
                transaction_id += 1
    return pd.DataFrame(rows)

def create_sample_data():
    accounts = create_accounts()
    transactions = create_transactions(accounts)
    accounts.to_csv(RAW_DIR / "accounts.csv", index=False)
    transactions.to_csv(RAW_DIR / "transactions.csv", index=False)
    print("Sample financial data created in data/raw")

if __name__ == "__main__":
    create_sample_data()

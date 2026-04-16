
import numpy as np
import pandas as pd

def build_forecast(monthly_df: pd.DataFrame) -> pd.DataFrame:
    overall = (
        monthly_df.groupby("year_month", as_index=False)
        .agg(
            total_revenue=("total_revenue", "sum"),
            total_expense=("total_expense", "sum"),
            net_contribution=("net_contribution", "sum"),
            transaction_count=("transaction_count", "sum")
        )
        .sort_values("year_month")
        .reset_index(drop=True)
    )
    overall["expected_net_contribution"] = overall["net_contribution"].rolling(window=3, min_periods=1).mean().shift(1)
    overall["expected_net_contribution"] = overall["expected_net_contribution"].fillna(overall["net_contribution"].expanding().mean())
    overall["variance_from_expected"] = overall["net_contribution"] - overall["expected_net_contribution"]
    overall["variance_pct"] = np.where(
        overall["expected_net_contribution"] != 0,
        overall["variance_from_expected"] / overall["expected_net_contribution"],
        0
    )
    return overall

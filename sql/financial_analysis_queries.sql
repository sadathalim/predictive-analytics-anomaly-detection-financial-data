
WITH monthly_totals AS (
    SELECT
        year_month,
        SUM(total_revenue) AS total_revenue,
        SUM(total_expense) AS total_expense,
        SUM(net_contribution) AS net_contribution,
        SUM(transaction_count) AS transaction_count
    FROM monthly_metrics
    GROUP BY year_month
),
branch_summary AS (
    SELECT
        branch,
        SUM(total_revenue) AS branch_revenue,
        SUM(total_net) AS branch_net,
        AVG(risk_score) AS avg_risk_score
    FROM account_risk_metrics
    GROUP BY branch
),
ranked_accounts AS (
    SELECT
        account_id,
        customer_name,
        branch,
        segment,
        risk_score,
        risk_band,
        ROW_NUMBER() OVER (PARTITION BY branch ORDER BY risk_score DESC) AS branch_risk_rank
    FROM account_risk_metrics
)
SELECT * FROM monthly_totals;

SELECT * FROM branch_summary ORDER BY avg_risk_score DESC;

SELECT * FROM ranked_accounts WHERE branch_risk_rank <= 5;

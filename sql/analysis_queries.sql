-- ============================================================
-- Personal Finance Intelligence — SQL Analysis Queries
-- Run each query in Supabase SQL Editor
-- ============================================================


-- ────────────────────────────────────────────────────────────
-- Q1: Monthly Spend Per User — Is It Growing?
-- ────────────────────────────────────────────────────────────
-- Aggregates total spend per month across all users, with
-- month-over-month growth rate to identify spending trends.

SELECT
    TO_CHAR(date, 'YYYY-MM') AS month,
    COUNT(*)                  AS total_transactions,
    ROUND(SUM(amount), 2)     AS total_spend,
    ROUND(AVG(amount), 2)     AS avg_transaction,
    COUNT(DISTINCT user_id)   AS active_users,
    ROUND(
        (SUM(amount) - LAG(SUM(amount)) OVER (ORDER BY TO_CHAR(date, 'YYYY-MM')))
        / NULLIF(LAG(SUM(amount)) OVER (ORDER BY TO_CHAR(date, 'YYYY-MM')), 0)
        * 100, 2
    ) AS mom_growth_pct
FROM transactions
GROUP BY TO_CHAR(date, 'YYYY-MM')
ORDER BY month;


-- ────────────────────────────────────────────────────────────
-- Q2: Savings Rate Per User
-- ────────────────────────────────────────────────────────────
-- Compares actual monthly spend against declared monthly income
-- Savings rate = (income - spend) / income * 100

SELECT
    u.user_id,
    u.first_name || ' ' || u.last_name AS full_name,
    u.monthly_income,
    ROUND(SUM(t.amount), 2) AS total_spend_12m,
    ROUND(SUM(t.amount) / 12, 2) AS avg_monthly_spend,
    ROUND(
        (u.monthly_income - SUM(t.amount) / 12) 
        / u.monthly_income * 100, 2
    ) AS savings_rate_pct,
    CASE
        WHEN (u.monthly_income - SUM(t.amount)/12) / u.monthly_income * 100 > 30 THEN 'Healthy'
        WHEN (u.monthly_income - SUM(t.amount)/12) / u.monthly_income * 100 > 10 THEN 'Moderate'
        WHEN (u.monthly_income - SUM(t.amount)/12) / u.monthly_income * 100 > 0 THEN 'At Risk'
        ELSE 'Overspending'
    END AS savings_health
FROM users u
JOIN transactions t ON u.user_id = t.user_id
GROUP BY u.user_id, u.first_name, u.last_name, u.monthly_income
ORDER BY savings_rate_pct ASC
LIMIT 20;


-- ────────────────────────────────────────────────────────────
-- Q3: Top Merchants by Total Wallet Share
-- ────────────────────────────────────────────────────────────
-- Shows which merchants capture the largest share of all spending

WITH total AS (
    SELECT SUM(amount) AS grand_total FROM transactions
)
SELECT
    t.merchant,
    t.category,
    COUNT(*)                          AS transaction_count,
    COUNT(DISTINCT t.user_id)         AS unique_users,
    ROUND(SUM(t.amount), 2)           AS total_revenue,
    ROUND(SUM(t.amount) / total.grand_total * 100, 2) AS wallet_share_pct,
    ROUND(SUM(t.amount) / COUNT(DISTINCT t.user_id), 2) AS revenue_per_user
FROM transactions t, total
GROUP BY t.merchant, t.category, total.grand_total
ORDER BY total_revenue DESC
LIMIT 15;


-- ────────────────────────────────────────────────────────────
-- Q4: Fraud-Adjacent Anomaly Detection
-- ────────────────────────────────────────────────────────────
-- Flags users whose monthly spend jumped >2 standard deviations
-- above their personal average in any given month

WITH monthly_spend AS (
    SELECT
        user_id,
        TO_CHAR(date, 'YYYY-MM') AS month,
        SUM(amount) AS spend
    FROM transactions
    GROUP BY user_id, TO_CHAR(date, 'YYYY-MM')
),
user_stats AS (
    SELECT
        user_id,
        AVG(spend)    AS avg_spend,
        STDDEV(spend) AS std_spend
    FROM monthly_spend
    GROUP BY user_id
)
SELECT
    ms.user_id,
    u.first_name || ' ' || u.last_name AS full_name,
    ms.month,
    ROUND(ms.spend, 2)          AS month_spend,
    ROUND(us.avg_spend, 2)      AS user_avg,
    ROUND(us.std_spend, 2)      AS user_std,
    ROUND((ms.spend - us.avg_spend) / NULLIF(us.std_spend, 0), 2) AS z_score
FROM monthly_spend ms
JOIN user_stats us ON ms.user_id = us.user_id
JOIN users u ON ms.user_id = u.user_id
WHERE us.std_spend > 0
  AND (ms.spend - us.avg_spend) / us.std_spend > 2
ORDER BY z_score DESC
LIMIT 20;


-- ────────────────────────────────────────────────────────────
-- Q5: Cohort Analysis — Spending by Join Month Over Time
-- ────────────────────────────────────────────────────────────
-- Groups users by the month they joined, then tracks their
-- average monthly spend in each subsequent month

WITH user_cohort AS (
    SELECT
        user_id,
        TO_CHAR(join_date, 'YYYY-MM') AS cohort_month
    FROM users
),
monthly_activity AS (
    SELECT
        t.user_id,
        uc.cohort_month,
        TO_CHAR(t.date, 'YYYY-MM') AS activity_month,
        SUM(t.amount) AS spend
    FROM transactions t
    JOIN user_cohort uc ON t.user_id = uc.user_id
    GROUP BY t.user_id, uc.cohort_month, TO_CHAR(t.date, 'YYYY-MM')
)
SELECT
    cohort_month,
    activity_month,
    COUNT(DISTINCT user_id)        AS active_users,
    ROUND(AVG(spend), 2)           AS avg_spend_per_user,
    ROUND(SUM(spend), 2)           AS total_cohort_spend
FROM monthly_activity
GROUP BY cohort_month, activity_month
ORDER BY cohort_month, activity_month;


-- ────────────────────────────────────────────────────────────
-- Q6: City-Wise Spending Breakdown
-- ────────────────────────────────────────────────────────────
-- Analyzes spending patterns across cities with per-user metrics

SELECT
    t.city,
    COUNT(DISTINCT t.user_id)     AS unique_users,
    COUNT(*)                      AS total_transactions,
    ROUND(SUM(t.amount), 2)       AS total_spend,
    ROUND(AVG(t.amount), 2)       AS avg_transaction,
    ROUND(SUM(t.amount) / COUNT(DISTINCT t.user_id), 2) AS spend_per_user,
    ROUND(
        COUNT(*)::NUMERIC / COUNT(DISTINCT t.user_id), 1
    ) AS txns_per_user,
    MODE() WITHIN GROUP (ORDER BY t.category) AS top_category
FROM transactions t
GROUP BY t.city
ORDER BY total_spend DESC;

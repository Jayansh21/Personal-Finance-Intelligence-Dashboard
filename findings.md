# Spending Intelligence Findings

**Author:** Jayansh Jain  
**Date:** June 2026  
**Subject:** 12-Month Spending Intelligence Analysis — Personal Finance Dataset

---

## Executive Summary

This report summarizes key findings from a 12-month analysis of **500 users** and **50,000 transactions** across 6 spending categories (June 2025 – May 2026). The analysis covers spending trends, savings health, merchant concentration, cohort behavior, and anomaly detection.

> [!NOTE]
> All findings presented below can be interactively explored on the **[Live Tableau Dashboard](https://public.tableau.com/app/profile/jayansh.jain/viz/PersonalFinanceIntelligenceDashboard/ExecutiveOverview)**, which is organized into three dedicated tabs for clarity and readability:
> * **Tab 1: Executive Overview** (General trends, category splits, and top merchants)
> * **Tab 2: Savings Health & Demographics** (Savings segments and city-level spend distribution)
> * **Tab 3: Advanced Analytics** (Cohort spend retention and statistical anomaly logs)

---

## Key Findings

### 1. Spending Grew 5x Over 12 Months, Driven by User Onboarding

- Monthly spending grew from **₹9.18M** (June 2025) to **₹47.99M** (May 2026) — a **~423% increase** over 12 months.
- Active users scaled from **192** to **443** over the same period.
- MoM growth peaked at **20.74%** in January 2026, followed by **20.13%** in July 2025.
- The sharpest slowdown was February 2026 at only **2.13%** MoM growth, suggesting market saturation or seasonal effect.
- **Insight:** The spending growth is heavily correlated with new user onboarding. Per-user spend remained relatively stable (~₹5,600–₹5,900 avg transaction), meaning volume growth is driving revenue — not deeper wallet penetration.

### 2. 43% of Users Are Financially Healthy, But 24% Are Overspending

- **214 users (42.8%)** maintain a savings rate above 30% — classified as "Healthy."
- **129 users (25.8%)** are in the "Moderate" zone (10–30% savings rate).
- **35 users (7%)** are "At Risk" (0–10% savings rate).
- **122 users (24.4%)** are spending more than their declared income — classified as "Overspending."
- The worst case: **Pooja Singh** (User 375) has a savings rate of **-216.48%**, spending ₹63,297/month against a ₹20,000 income.
- **Insight:** Nearly 1 in 4 users is overspending — a significant financial distress signal. This segment is high priority for budgeting nudges, spending alerts, and potential churn prevention.

### 3. No Single Merchant Dominates — Healthy Wallet Diversity

- The top merchant, **Flipkart** (Shopping), captures only **2.64%** of total wallet share with ₹7.55M in revenue across 373 unique users.
- **SBI Card EMI** follows at **2.55%** (₹7.31M), and **IKEA** at **2.54%** (₹7.28M).
- The top 15 merchants collectively account for approximately **36%** of total spend.
- **Shopping** is the highest-spend category at **₹100.97M** (35.3% of total volume), followed by **EMI** at **₹66.84M**.
- **Subscriptions** is the lowest at **₹3.92M** — expected given the low per-transaction amount (₹99–₹1,500 range).
- **Insight:** Low merchant concentration reduces platform dependency risk. However, Shopping + EMI together account for ~59% of spend, creating a category-level concentration worth monitoring.

---

## Additional Observations

### Cohort Retention
- The earliest cohort (joined **December 2024**, 18 users) shows stable monthly spend of **₹43K–₹57K** per user across all 12+ months — indicating strong retention with no significant drop-off.
- Newer cohorts ramp up spending within their first 2–3 months, suggesting effective onboarding.

### Anomaly Detection
- **20+ anomalous user-months** were flagged using Z-score > 2 threshold.
- The highest Z-score: **3.10** — **Riya Desai** (User 470) spent **₹385,175** in September 2025 against her personal average of **₹73,476** (std dev: ₹100,440).
- Other notable spikes: **Bhavna Agarwal** (Z=3.02, ₹134,871 vs avg ₹46,912) and **Swati Pandey** (Z=2.91, ₹98,325 vs avg ₹46,616).
- Anomalies are distributed across multiple months — not clustered in a single period.

### City Breakdown
- **Coimbatore** leads in total spend with 335 unique users and 7,388 transactions.
- **Visakhapatnam** (322 users), **Bangalore** (312 users), and **Kolkata** (321 users) round out the top 4.
- The dominant spending category across all top cities is **Food**.

---

## Recommendations

### 1. Launch Targeted Budgeting Alerts for Overspending Users
122 users (24.4%) are spending beyond their income. Implement in-app spending alerts when monthly spend exceeds 80% of declared income. Consider push notifications with category-specific tips (e.g., "Your Food spending is 40% above your average this month"). This could reduce financial distress-driven churn.

### 2. Develop Merchant Partnerships in Shopping & EMI Categories
Shopping and EMI together represent ~59% of total spend volume. Negotiate cashback or rewards partnerships with top merchants like **Flipkart**, **IKEA**, and **SBI Card EMI** to increase user stickiness. Revenue-per-user is highest for EMI merchants (₹21K–₹22K), making them prime partnership targets.

### 3. Productionize Anomaly Monitoring
The Z-score method successfully identified spending spikes like Riya Desai's ₹3.85L month (5.2x her average). Build this into a real-time monitoring pipeline that triggers automated fraud checks or user notifications when monthly spend deviates >2σ from personal baselines. Start with the ~10 users showing Z-scores above 2.7.

---

## Methodology

| Component | Detail |
|---|---|
| Dataset | 500 synthetic users, 50,000 transactions, 12 months |
| Database | PostgreSQL (Supabase) |
| Analysis | SQL (6 analytical queries), Python (Pandas, NumPy, Matplotlib) |
| Visualization | Tableau Public |
| Anomaly Method | Z-score (threshold: >2 standard deviations from user mean) |
| Savings Segments | Healthy (>30%), Moderate (10–30%), At Risk (0–10%), Overspending (<0%) |

---

*This analysis was conducted on a synthetic dataset designed to simulate realistic personal finance transaction patterns. Findings are directional and demonstrate analytical methodology applicable to real-world fintech data.*

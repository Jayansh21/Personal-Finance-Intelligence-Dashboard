# Personal Finance & Spending Intelligence

A data analytics project that explores spending behavior, savings health, merchant patterns, and anomaly detection across 50,000 synthetic financial transactions — built end-to-end from data generation through interactive dashboards.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Supabase-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://supabase.com)
[![Tableau](https://img.shields.io/badge/Tableau-Public-E97627?style=flat-square&logo=tableau&logoColor=white)](https://public.tableau.com)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white)](https://jupyter.org)

**[Live Dashboard](https://public.tableau.com/app/profile/jayansh.jain/viz/PersonalFinanceIntelligenceDashboard/Dashboard1?publish=yes)** · **[Findings Report](findings.md)** · **[EDA Notebook](finance_eda.ipynb)**

---

## What This Project Does

Simulates a fintech analytics workflow end-to-end: generates a realistic transaction dataset, loads it into a relational database, runs SQL-based business intelligence queries, performs exploratory analysis in Python, and surfaces insights through an interactive Tableau dashboard.

The analysis answers six business questions:
1. Is user spending growing month-over-month?
2. What proportion of users are financially healthy vs. overspending?
3. Which merchants capture the largest wallet share?
4. Can we detect anomalous spending spikes statistically?
5. How does spending behavior differ across user cohorts?
6. What are the city-level spending patterns?

---

## Architecture

```
  Dataset Generation          Storage             Analysis              Output
 ┌──────────────────┐   ┌───────────────┐   ┌─────────────────┐   ┌──────────────────┐
 │  Python Script   │──>│  CSV Files    │──>│  PostgreSQL     │──>│  Tableau Public   │
 │  500 users       │   │  users.csv    │   │  (Supabase)     │   │  5-View Dashboard │
 │  50K transactions│   │  txns.csv     │   │  6 SQL Queries  │   └────────┬─────────┘
 │  85 merchants    │   │  merchants.csv│   └─────────────────┘            │
 └──────────────────┘   └───────┬───────┘                                  v
                                │           ┌─────────────────┐   ┌──────────────────┐
                                └──────────>│  Jupyter / Colab│──>│  Findings Report │
                                            │  Pandas + Matplotlib  │  Insights +      │
                                            │  EDA + Z-scores │   │  Recommendations │
                                            └─────────────────┘   └──────────────────┘
```

---

## Results

**Spending trend:** Monthly volume grew from 9.18M to 47.99M over 12 months (~423%), closely tracking user onboarding (192 to 443 active users). Per-transaction averages held steady around 5,700, so growth is volume-driven, not depth-driven.

**Savings segmentation:** 214 users (43%) maintain healthy savings rates above 30%. But 122 users (24%) are spending beyond their declared income — a segment worth targeting with budgeting tools.

**Merchant concentration:** Low. The top merchant (Flipkart) holds only 2.64% wallet share. The top 15 merchants combined account for roughly 36%. Shopping and EMI categories together represent ~59% of total spend volume.

**Anomaly detection:** Z-score analysis (threshold > 2σ) flagged 20+ anomalous user-months. The most severe: a user spent 3.85L in a single month against a 73K personal average (Z = 3.10).

Detailed numbers, methodology, and recommendations are in the [findings report](findings.md).

---

## Sample Outputs

#### Monthly Spending Trend & MoM Growth
![Monthly spend trend with area chart and month-over-month percentage change](images/mom_trend.png)

#### Spending Distribution by Category
![Category distribution across total spend, transaction share, and average transaction size](images/category_distribution.png)

#### Cohort Retention Heatmap
![Cohort heatmap showing average spend and active users by join month over time](images/cohort_heatmap.png)

#### Anomaly Detection (Z-Score)
![Anomaly detection showing Z-score distribution, flagged users, and spending comparisons](images/anomaly_detection.png)

---

## Project Structure

```
personal-finance-intelligence/
│
├── data/
│   ├── transactions.csv          # 50,000 transaction records across 12 months
│   ├── users.csv                 # 500 user profiles with income data
│   └── merchants.csv             # 85 unique merchants mapped to categories
│
├── sql/
│   ├── schema.sql                # Table definitions, foreign keys, indexes
│   └── analysis_queries.sql      # 6 analytical queries with business context
│
├── scripts/
│   ├── generate_dataset.py       # Dataset generator (Python stdlib, no dependencies)
│   └── extract_merchants.py      # Merchant extraction from transaction data
│
├── images/                       # EDA charts + SQL query result screenshots
│
├── finance_eda.ipynb             # Exploratory data analysis notebook
├── findings.md                   # Analysis findings and recommendations
├── .gitignore
└── README.md
```

---

## Tech Stack

| Layer | Tool | What it does here |
|---|---|---|
| Data generation | Python (stdlib only) | Builds 50K transactions with weighted categories, income distributions, and injected anomalies |
| Database | PostgreSQL via Supabase | Normalized schema with 3 tables, 8 indexes, referential integrity |
| SQL analysis | 6 custom queries | Window functions (LAG), CTEs, STDDEV-based anomaly detection, cohort grouping |
| Exploratory analysis | Pandas, NumPy, Matplotlib, Seaborn | Distribution plots, cohort heatmaps, Z-score flagging |
| Visualization | Tableau Public | 5-view interactive dashboard with LOD expressions and cross-filtering |
| Anomaly method | Z-score (>2σ) | Flags monthly spend deviating >2 standard deviations from user baseline |

---

## Running It Yourself

**Generate the dataset** (no external dependencies):
```bash
python scripts/generate_dataset.py
python scripts/extract_merchants.py
```

**Database setup:**
1. Create a free project on [Supabase](https://supabase.com)
2. Run `sql/schema.sql` in the SQL Editor
3. Import CSVs into their respective tables (order: users, merchants, transactions)
4. Run queries from `sql/analysis_queries.sql`

**EDA notebook:**
Open `finance_eda.ipynb` in [Google Colab](https://colab.research.google.com) or Jupyter. Upload both CSVs and run all cells.

---

## Contact

**Jayansh Jain** — [GitHub](https://github.com/Jayansh21) · [LinkedIn](https://www.linkedin.com/in/jayansh1021/) · jjayansh1021@gmail.com

# Telco Customer Churn Analysis (Python + Power BI)

End-to-end analytics project exploring the **Telco Customer Churn** dataset (**7,043 customers**). I used **Python (pandas)** to clean the data, analyze churn drivers, and export high-risk segments, then built an interactive **Power BI** dashboard to turn the findings into actionable retention insights.

## Dashboard Preview
![Telco Customer Churn Dashboard](dashboard.png)

## Business Problem
Acquiring a new telecom customer costs significantly more than retaining an existing one. The goal of this project was to answer three practical questions:
1. How much monthly recurring revenue (MRR) is being lost to churn?
2. Which customer groups (tenure, contract type, payment method) have the highest churn rate?
3. Which customers are at the highest risk of leaving and should be prioritized by the retention team?

## What I Built
- **Data Cleaning & EDA (Python / pandas):** Cleaned missing values and data types, calculated core churn KPIs, analyzed churn across tenure groups, contract types, and payment methods, and exported summary charts and a high-risk customer list.
- **Interactive Dashboard (Power BI):** Built an executive overview featuring KPI cards (`Total Customers`, `Churned Customers`, `Churn Rate %`, `Lost MRR`), interactive slicers (`Contract`, `InternetService`, `SeniorCitizen`), churn breakdown charts, and a filtered **High-Risk Customers** table (`Month-to-month`, tenure `≤ 12 months`).

## Key Insights & Numbers
- **Overall Churn:** Out of **7,043** customers, **1,869** churned (**26.54%** churn rate), resulting in **$139,131** in lost MRR.
- **Early-Stage Risk:** Customers in their first **0–6 months** have the highest churn rate at **52.94%**, dropping steadily to **9.51%** for customers staying **49–72 months**.
- **Contract Type:** **Month-to-month** contracts churn at **42.71%**, compared to **11.27%** for one-year and **2.83%** for two-year contracts.
- **Payment Method:** Customers paying via **Electronic check** show a **45.29%** churn rate — more than double the rate of automatic payment methods (~15–17%).

## Tech Stack
- **Python:** pandas (data cleaning, aggregation, exploratory analysis, visualizations)
- **BI & Visualization:** Power BI Desktop (measures, KPI formatting, interactive filtering)

## Repository Structure
- `churn_analysis.py` — Python script for data cleaning, KPI calculations, and chart generation
- `telco_chrun_dashboard.pbix` — Interactive Power BI dashboard file
- `dashboard.png` — Screenshot of the Power BI dashboard
- `outputs/` — Exported Python charts and CSV summary files

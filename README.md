# Customer Churn Analysis — Revenue Impact Dashboard

## Live Dashboard
🔗 [View on Tableau Public](https://public.tableau.com/app/profile/animesh.parab/viz/Book2_17781495507280/CustomerChurnRevenueImpactDashboard)

## Project Overview
Analysis of customer churn patterns to identify key factors driving attrition and quantify the revenue impact. Built to answer one question: **where is the money walking out?**

## Key Findings
- **₹16,69,570** in annual revenue at risk from churned customers
- **Month-to-month** contracts account for ₹14,50,165 (87%) of that revenue loss
- **Electronic check** customers churn at 45.29% — nearly 3x the average
- **0-12 month** customers have the highest churn rate at 47.68%
- **2,468** currently active customers are classified as High Risk

## Recommendation
Target month-to-month customers paying via Electronic Check with contract upgrade incentives. This single segment represents the majority of revenue at risk and is actionable immediately.

## Project Structure
```
customer-churn-analysis/
├── data/
│   ├── raw/                          # Original Telco dataset
│   └── processed/
│       └── churn_tableau_ready.csv   # Enriched dataset with business metrics
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_analysis.ipynb
│   └── 04_business_metrics.ipynb     # Revenue impact & risk scoring
├── src/
│   ├── data_processing.py
│   └── business_metrics.py           # Business metric engineering
├── visualizations/                   # Exported charts
├── TABLEAU_REBUILD_GUIDE.md
├── requirements.txt
└── README.md
```

## Setup
```bash
pip install -r requirements.txt
```

Run notebooks in order:
```
01_data_cleaning.ipynb → 02_eda.ipynb → 03_analysis.ipynb → 04_business_metrics.ipynb
```

## Engineered Features
| Feature | Description |
|---------|-------------|
| `AnnualRevenue` | Monthly charges × 12 |
| `RevenueAtRisk` | Annual revenue of churned customers |
| `ChurnRiskScore` | Rule-based risk score (0-100) |
| `RiskSegment` | High / Medium / Low risk classification |
| `TenureSegment` | Cohort grouping by tenure |
| `EstimatedCLV` | Estimated customer lifetime value |
| `LostCLV` | CLV lost from churned customers |

## Tools Used
- Python (pandas, numpy, matplotlib, seaborn)
- Jupyter Notebooks
- Tableau Public

## Dataset
[Telco Customer Churn — IBM Watson Analytics](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

## Author
Animesh Parab

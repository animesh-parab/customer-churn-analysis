# Tableau Dashboard Rebuild — Director Level

## Data Source
Connect to: `data/processed/churn_tableau_ready.csv`

---

## Dashboard Layout: Story Flow
**Problem → Insight → Action** (left to right, top to bottom)

---

## Sheet 1 — KPI Banner (top row, 4 cards)

| KPI | Formula | Format |
|-----|---------|--------|
| Churn Rate | `SUM(Churn)/COUNT(CustomerID)` | % red color |
| Annual Revenue at Risk | `SUM(RevenueAtRisk)` | $ green |
| High Risk Customers | `COUNTIF(RiskSegment = "High Risk")` | number orange |
| Avg Monthly Charges (Churned) | filter Churn=1, AVG(MonthlyCharges) | $ |

---

## Sheet 2 — Revenue at Risk by Contract (bar chart)
- Rows: Contract
- Columns: SUM(RevenueAtRisk)
- Color: Red gradient by value
- Sort: Descending
- Add label on bars showing $ value
- **Title: "Where is the money walking out?"**

---

## Sheet 3 — Churn Rate by Risk Segment (bar chart)
- Rows: RiskSegment
- Columns: AVG(Churn) → format as %
- Color: Red/Orange/Green by segment
- **Title: "X% of customers are High Risk"**

---

## Sheet 4 — Revenue at Risk by Tenure Cohort (dual axis)
- Primary axis: SUM(RevenueAtRisk) as bars
- Secondary axis: AVG(Churn) as line
- X axis: TenureSegment
- **Title: "Early customers churn most — and cost most"**

---

## Sheet 5 — Churn by Payment Method (horizontal bar)
- Rows: PaymentMethod
- Columns: AVG(Churn) as %
- Highlight Electronic check in red
- **Title: "Electronic check customers churn 2x more"**

---

## Sheet 6 — High Risk Customer Table (text table)
- Filter: RiskSegment = "High Risk"
- Show: Contract, PaymentMethod, TenureSegment, MonthlyCharges, ChurnRiskScore
- Sort by ChurnRiskScore descending
- **Title: "Top At-Risk Segments to Target"**

---

## Dashboard Assembly

### Layout (1280x800)
```
[Churn Rate] [Revenue at Risk] [High Risk Count] [Avg Charges Churned]
[Revenue at Risk by Contract    ] [Churn by Risk Segment             ]
[Revenue at Risk by Tenure Cohort (full width)                       ]
[Churn by Payment Method        ] [High Risk Segment Table           ]
```

### Filters to add (top right)
- Contract Type
- Internet Service
- Tenure Segment

### Color Rules
- Churned / High Risk = #E74C3C (red)
- Medium Risk = #E67E22 (orange)
- Retained / Low Risk = #2ECC71 (green)
- Bars/charts = #3498DB (blue)

---

## The "So What" Text Box (bottom of dashboard)
Add a text object with:

> **Key Finding:** Month-to-month customers on Fiber Optic paying via Electronic Check
> represent the highest churn risk. Targeting this segment with contract upgrade incentives
> could recover an estimated $X in annual revenue.

Replace $X with your actual SUM(RevenueAtRisk) filtered to that segment.

---

## Save & Publish
1. File → Save to Tableau Public (free, gives you a shareable URL)
2. Copy the URL into your GitHub README
3. Also save as .twbx locally and commit to GitHub

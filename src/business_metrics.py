"""
Business-level metric engineering for churn dashboard
Produces director-ready data with revenue impact and risk segmentation
"""

import pandas as pd
import numpy as np

def load_and_prepare(filepath):
    df = pd.read_csv(filepath)

    # Standardize churn column to 0/1
    if df['Churn'].dtype == object:
        df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})

    # Convert TotalCharges to numeric (has spaces in raw Telco dataset)
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df['TotalCharges'] = df['TotalCharges'].fillna(df['MonthlyCharges'])

    return df

def add_revenue_impact(df):
    """Revenue at risk = churned customer monthly charges * 12 (annualized)"""
    df['AnnualRevenue'] = df['MonthlyCharges'] * 12
    df['RevenueAtRisk'] = df['Churn'] * df['AnnualRevenue']
    return df

def add_tenure_segments(df):
    """Segment customers by tenure for cohort analysis"""
    bins = [0, 12, 24, 48, 72]
    labels = ['0-12 months', '13-24 months', '25-48 months', '49-72 months']
    df['TenureSegment'] = pd.cut(df['tenure'], bins=bins, labels=labels, include_lowest=True)
    return df

def add_churn_risk_score(df):
    """
    Simple rule-based risk score (0-100).
    High risk = month-to-month + fiber optic + electronic check + low tenure
    """
    score = pd.Series(0, index=df.index)

    # Contract type (biggest driver)
    score += (df['Contract'] == 'Month-to-month') * 35

    # Payment method
    score += (df['PaymentMethod'] == 'Electronic check') * 20

    # Internet service
    score += (df['InternetService'] == 'Fiber optic') * 20

    # Low tenure (< 12 months)
    score += (df['tenure'] <= 12) * 15

    # No tech support
    if 'TechSupport' in df.columns:
        score += (df['TechSupport'] == 'No') * 10

    df['ChurnRiskScore'] = score
    df['RiskSegment'] = pd.cut(
        df['ChurnRiskScore'],
        bins=[-1, 30, 60, 100],
        labels=['Low Risk', 'Medium Risk', 'High Risk']
    )
    return df

def add_clv(df):
    """Simplified Customer Lifetime Value estimate"""
    # Avg monthly charges * expected remaining tenure
    max_tenure = df['tenure'].max()
    df['RemainingTenure'] = max_tenure - df['tenure']
    df['EstimatedCLV'] = df['MonthlyCharges'] * df['RemainingTenure']
    df['LostCLV'] = df['Churn'] * df['EstimatedCLV']
    return df

def build_summary_kpis(df):
    """Print director-level KPI summary"""
    total = len(df)
    churned = df['Churn'].sum()
    churn_rate = churned / total * 100
    revenue_at_risk = df['RevenueAtRisk'].sum()
    lost_clv = df['LostCLV'].sum()
    high_risk = (df['RiskSegment'] == 'High Risk').sum()

    print("=" * 50)
    print("DIRECTOR-LEVEL KPI SUMMARY")
    print("=" * 50)
    print(f"Total Customers       : {total:,}")
    print(f"Churned Customers     : {churned:,}")
    print(f"Churn Rate            : {churn_rate:.2f}%")
    print(f"Annual Revenue at Risk: ${revenue_at_risk:,.0f}")
    print(f"Lost CLV (churned)    : ${lost_clv:,.0f}")
    print(f"High Risk Customers   : {high_risk:,}")
    print("=" * 50)

    # Top churn driver
    contract_churn = df.groupby('Contract')['Churn'].mean() * 100
    print(f"\nChurn Rate by Contract:\n{contract_churn.round(2)}")

    payment_churn = df.groupby('PaymentMethod')['Churn'].mean() * 100
    print(f"\nChurn Rate by Payment Method:\n{payment_churn.round(2)}")

def export_for_tableau(df, output_path):
    """Export enriched dataset for Tableau"""
    df.to_csv(output_path, index=False)
    print(f"\nTableau-ready data exported to: {output_path}")

if __name__ == "__main__":
    INPUT  = "../data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
    OUTPUT = "../data/processed/churn_tableau_ready.csv"

    df = load_and_prepare(INPUT)
    df = add_revenue_impact(df)
    df = add_tenure_segments(df)
    df = add_churn_risk_score(df)
    df = add_clv(df)

    build_summary_kpis(df)
    export_for_tableau(df, OUTPUT)

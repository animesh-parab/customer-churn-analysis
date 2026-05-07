"""
Data processing utilities for customer churn analysis
"""

import pandas as pd
import numpy as np

def load_data(filepath):
    """Load raw data from CSV or Excel file"""
    if filepath.endswith('.csv'):
        return pd.read_csv(filepath)
    elif filepath.endswith(('.xlsx', '.xls')):
        return pd.read_excel(filepath)
    else:
        raise ValueError("Unsupported file format")

def clean_data(df):
    """Basic data cleaning operations"""
    # Remove duplicates
    df = df.drop_duplicates()
    
    # Handle missing values
    print(f"Missing values:\n{df.isnull().sum()}")
    
    return df

def get_churn_rate(df, churn_column='Churn'):
    """Calculate overall churn rate"""
    churn_rate = df[churn_column].mean() * 100
    return round(churn_rate, 2)

def export_for_tableau(df, output_path):
    """Export cleaned data for Tableau"""
    df.to_csv(output_path, index=False)
    print(f"Data exported to {output_path}")

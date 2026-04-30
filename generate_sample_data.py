"""
Generate sample data for testing the Business Analyst Copilot.

Run this script to create sample CSV files for testing:
    python generate_sample_data.py
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os


def generate_sales_data(filename='data/sales_sample.csv'):
    """Generate sample sales data."""
    np.random.seed(42)
    
    dates = [datetime(2024, 1, 1) + timedelta(days=x) for x in range(365)]
    products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
    regions = ['North', 'South', 'East', 'West', 'Central']
    
    data = {
        'Date': np.repeat(dates, 5),
        'Product': products * 365,
        'Region': np.tile(regions, 365),
        'Units_Sold': np.random.randint(10, 200, 1825),
        'Unit_Price': np.random.uniform(10, 100, 1825),
        'Revenue': np.random.uniform(500, 15000, 1825),
        'Customer_Satisfaction': np.random.uniform(2, 5, 1825),
    }
    
    df = pd.DataFrame(data)
    df['Revenue'] = df['Units_Sold'] * df['Unit_Price']
    df['Date'] = pd.to_datetime(df['Date'])
    
    os.makedirs('data', exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"✅ Created {filename}")


def generate_customer_data(filename='data/customers_sample.csv'):
    """Generate sample customer data."""
    np.random.seed(42)
    
    n_customers = 500
    
    data = {
        'Customer_ID': range(1, n_customers + 1),
        'Age': np.random.randint(18, 80, n_customers),
        'Purchase_Count': np.random.randint(1, 50, n_customers),
        'Total_Spent': np.random.uniform(100, 10000, n_customers),
        'Avg_Order_Value': np.random.uniform(20, 500, n_customers),
        'Customer_Lifetime_Value': np.random.uniform(1000, 50000, n_customers),
        'Churn_Risk': np.random.choice(['Low', 'Medium', 'High'], n_customers),
        'Region': np.random.choice(['North', 'South', 'East', 'West'], n_customers),
        'Member_Since': [datetime(2020, 1, 1) + timedelta(days=int(x)) 
                        for x in np.random.uniform(0, 1460, n_customers)],
    }
    
    df = pd.DataFrame(data)
    df['Member_Since'] = pd.to_datetime(df['Member_Since'])
    
    os.makedirs('data', exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"✅ Created {filename}")


def generate_financial_data(filename='data/financials_sample.csv'):
    """Generate sample financial data."""
    np.random.seed(42)
    
    months = pd.date_range(start='2022-01-01', end='2024-12-31', freq='M')
    departments = ['Sales', 'Marketing', 'Operations', 'R&D', 'HR']
    
    data = {
        'Month': np.repeat(months, 5),
        'Department': departments * len(months),
        'Revenue': np.random.uniform(50000, 500000, len(months) * 5),
        'Expenses': np.random.uniform(20000, 200000, len(months) * 5),
        'Headcount': np.random.randint(5, 50, len(months) * 5),
        'Projects_Completed': np.random.randint(0, 20, len(months) * 5),
    }
    
    df = pd.DataFrame(data)
    df['Profit'] = df['Revenue'] - df['Expenses']
    df['ROI'] = (df['Profit'] / df['Expenses']) * 100
    df['Month'] = pd.to_datetime(df['Month'])
    
    os.makedirs('data', exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"✅ Created {filename}")


def generate_performance_data(filename='data/performance_sample.csv'):
    """Generate sample performance metrics data."""
    np.random.seed(42)
    
    n_records = 1000
    
    data = {
        'Employee_ID': np.random.randint(1000, 2000, n_records),
        'Department': np.random.choice(['Sales', 'Support', 'Engineering', 'Marketing'], n_records),
        'Performance_Score': np.random.uniform(1, 5, n_records),
        'Tasks_Completed': np.random.randint(5, 100, n_records),
        'Hours_Worked': np.random.uniform(35, 50, n_records),
        'Attendance_Rate': np.random.uniform(0.8, 1.0, n_records),
        'Sick_Days': np.random.randint(0, 20, n_records),
        'Training_Hours': np.random.randint(0, 40, n_records),
        'Promotion_Eligible': np.random.choice(['Yes', 'No'], n_records, p=[0.3, 0.7]),
    }
    
    df = pd.DataFrame(data)
    
    os.makedirs('data', exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"✅ Created {filename}")


def main():
    """Generate all sample data files."""
    print("🔄 Generating sample data for testing...\n")
    
    generate_sales_data()
    generate_customer_data()
    generate_financial_data()
    generate_performance_data()
    
    print("\n✨ All sample data generated successfully!")
    print("\n📁 Sample files created in 'data/' folder:")
    print("   - sales_sample.csv")
    print("   - customers_sample.csv")
    print("   - financials_sample.csv")
    print("   - performance_sample.csv")
    print("\n🚀 You can now run: streamlit run app.py")
    print("   And upload any of these files to test the application!")


if __name__ == "__main__":
    main()

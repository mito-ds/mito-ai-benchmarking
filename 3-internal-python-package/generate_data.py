#!/usr/bin/env python3
"""
Generate sample financial data for the RiskMetrics benchmark.
This script creates a realistic dataset with 2 years of daily returns.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_financial_data():
    """Generate realistic financial returns data."""
    # Set random seed for reproducibility
    np.random.seed(42)
    
    # Generate 2 years of daily data (excluding weekends)
    start_date = datetime(2022, 1, 1)
    end_date = datetime(2023, 12, 31)
    
    # Create business days only (exclude weekends)
    dates = pd.bdate_range(start=start_date, end=end_date, freq='D')
    n_days = len(dates)
    
    print(f"Generating {n_days} business days of data from {start_date.date()} to {end_date.date()}")
    
    # Create synthetic returns for 5 major tech stocks
    stocks = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']
    returns_data = pd.DataFrame()
    
    # Generate correlated returns (more realistic)
    base_volatility = 0.02  # 2% daily volatility
    base_return = 0.0005    # 0.05% daily return
    
    for i, stock in enumerate(stocks):
        # Add some correlation between stocks
        correlation_factor = 0.3 + (i * 0.1)  # Varying correlation
        
        # Generate base returns
        base_returns = np.random.normal(base_return, base_volatility, n_days)
        
        # Add some market correlation
        market_factor = np.random.normal(0, 0.01, n_days)
        stock_returns = base_returns + (correlation_factor * market_factor)
        
        # Add some stock-specific volatility
        stock_specific = np.random.normal(0, 0.005, n_days)
        stock_returns += stock_specific
        
        returns_data[stock] = stock_returns
    
    returns_data.index = dates
    
    # Add some realistic features
    # Add occasional large moves (market events)
    for i in range(5):  # 5 large market events
        event_day = np.random.randint(0, n_days)
        event_magnitude = np.random.choice([-0.05, -0.03, 0.03, 0.05])  # -5%, -3%, +3%, +5%
        
        for stock in stocks:
            returns_data.iloc[event_day, stocks.index(stock)] += event_magnitude
    
    return returns_data

def main():
    """Generate and save the financial data."""
    print("Generating sample financial data...")
    
    # Generate the data
    returns_data = generate_financial_data()
    
    # Save to CSV
    output_file = "data/stock_returns.csv"
    returns_data.to_csv(output_file)
    
    print(f"Data saved to {output_file}")
    print(f"Dataset shape: {returns_data.shape}")
    print(f"Date range: {returns_data.index[0].date()} to {returns_data.index[-1].date()}")
    print(f"Columns: {list(returns_data.columns)}")
    
    # Show some statistics
    print("\nSample statistics:")
    print(returns_data.describe())
    
    # Show last 20 days (what will be used in the benchmark)
    print(f"\nLast 20 days of data (what will be analyzed):")
    print(returns_data.tail(20))

if __name__ == "__main__":
    main()

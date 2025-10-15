# Benchmark 5: Portfolio Risk Analysis Tool

## Project Overview

You've been tasked with building a **Portfolio Risk Analysis Tool** that helps fund managers understand the risk characteristics of their investment portfolios. This tool starts with raw stock data from Snowflake and ends with an interactive web application where users can build portfolios and analyze their risk exposure.

## Project Requirements

### Phase 1: Data Import & Portfolio Risk Analysis (Jupyter Notebook)
1. **Connect to Snowflake** and import SP500 stock data with sector information
2. **Build portfolio risk analysis functions** including:
   - **Sector Exposure Analysis:**
     - Calculate portfolio weight by sector
     - Identify over/under-exposure to specific sectors
     - Compare sector allocation to market benchmark
   - **Volatility Analysis:**
     - Calculate individual stock volatility (standard deviation of returns)
     - Identify the most volatile stocks in the portfolio
     - Calculate portfolio-level volatility
     - Show volatility contribution by stock and sector
   - **Risk Metrics:**
     - Calculate Value at Risk (VaR) for the portfolio
     - Compute Maximum Drawdown
     - Calculate Beta (market sensitivity) for each stock
     - Portfolio correlation analysis
3. **Create visualizations** for risk insights:
   - Sector exposure pie chart and bar chart
   - Volatility ranking of portfolio stocks
   - Risk-return scatter plot
   - Correlation heatmap of portfolio holdings

### Phase 2: Interactive Portfolio Risk Dashboard (Streamlit)
1. **Build a Streamlit dashboard** with the following features:
   - **Portfolio Builder:**
     - Select stocks from available universe (SP500)
     - Set portfolio weights (with validation that weights sum to 100%)
     - Save and load different portfolio configurations
   - **Risk Analysis Panel:**
     - Date range selector (with validation for available data)
     - Risk metrics display (VaR, Max Drawdown, Volatility, Beta)
     - Sector exposure breakdown with benchmark comparison
   - **Interactive Visualizations:**
     - Sector exposure pie chart and bar chart
     - Volatility ranking of selected stocks
     - Risk-return scatter plot
     - Correlation heatmap of portfolio holdings
     - Portfolio performance over time
   - **Export functionality** for risk reports and portfolio data

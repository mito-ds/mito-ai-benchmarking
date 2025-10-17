# Benchmark 5: Portfolio Risk Analysis Tool

## Project Overview

You've been tasked with building a **Portfolio Risk Analysis Tool** that helps fund managers understand the risk characteristics of their investment portfolios. This tool starts with raw stock data from Snowflake and ends with an interactive web application where users can build portfolios and analyze their risk exposure.

## Project Requirements

### Phase 1: Data Import & Portfolio Risk Analysis (Jupyter Notebook)
1. **Connect to Snowflake** and import SP500 stock data with sector information
2. **Build portfolio risk analysis functions**:
Given a portfolio in the form of a list of stocks and their weights (summing to 100%), calculate the following risk metrics:

**Sector Exposure Analysis:**
- Calculate portfolio weight by sector

**Volatility Analysis:**
- Calculate individual stock volatility (standard deviation of returns)
- Identify the most volatile stocks in the portfolio
- Calculate portfolio-level volatility
- Show volatility contribution by stock and sector

**Risk Metrics:**
- Value at Risk (VaR) at a given confidence level for the portfolio.
- Maximum Drawdown for the portfolio.
- Portfolio correlation analysis.

3. **Create visualizations:**
Create some visualizations so that the user can easily understand the risk characteristics of the portfolio. Include:
- Sector exposure pie chart
- Top 3 most volatile stocks by volatility ranking 
- Risk-return scatter plot
- Correlation heatmap of portfolio holdings
- Portfolio performance over time

### Phase 2: Interactive Portfolio Risk Dashboard (Streamlit)
1. **Build a Streamlit dashboard** with the following features:
   - **Portfolio Builder:**
     - Select stocks from available universe (SP500)
     - Set portfolio weights (with validation that weights sum to 100%)
   - **Risk Analysis Panel:**
     - Risk metrics display (VaR, Max Drawdown, Portfolio correlation)
   - **Interactive Visualizations:**
     - Display the visualizations from the notebook
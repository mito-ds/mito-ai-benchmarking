# RiskMetrics Package Documentation

## Overview

RiskMetrics is a Python package for financial risk assessment and analysis. It provides comprehensive tools for calculating various risk metrics including Value at Risk (VaR), Conditional Value at Risk (CVaR), stress testing, and correlation analysis.

**Version:** 2.1.0  
**Author:** Financial Analytics Inc.

## Installation

```bash
pip install -e .
```

## Package Structure

```
riskmetrics/
├── __init__.py          # Package initialization and exports
├── calculator.py        # Core risk calculation functionality
├── portfolio.py         # Portfolio-level analysis
└── correlation.py       # Correlation analysis tools
```

## Main Classes

### 1. RiskCalculator

The main class for calculating financial risk metrics including VaR, CVaR, and stress testing.

#### Initialization
```python
from riskmetrics import RiskCalculator

calculator = RiskCalculator(confidence_level=0.95)
```

**Parameters:**
- `confidence_level` (float): Confidence level for risk calculations (default: 0.95)

#### Methods

##### `calculate_var(returns, method='historical')`
Calculate Value at Risk (VaR).

**Parameters:**
- `returns` (array-like): Historical returns data (minimum 30 observations recommended)
- `method` (str): Method for VaR calculation ('historical', 'parametric', 'monte_carlo')

**Returns:**
- `float`: VaR value, or `None` if insufficient data

**Example:**
```python
returns = [0.01, -0.02, 0.015, -0.01, 0.02]
var = calculator.calculate_var(returns, method='historical')
```

##### `calculate_cvar(returns)`
Calculate Conditional Value at Risk (CVaR).

**Parameters:**
- `returns` (array-like): Historical returns data (minimum 30 observations recommended)

**Returns:**
- `float`: CVaR value, or `None` if insufficient data

##### `stress_test(returns, stress_scenarios)`
Perform stress testing on portfolio returns.

**Parameters:**
- `returns` (array-like): Historical returns data (minimum 30 observations recommended)
- `stress_scenarios` (dict): Dictionary of stress scenarios

**Returns:**
- `dict`: Results for each stress scenario, or `None` if insufficient data

**Example:**
```python
stress_scenarios = {
    'Market Crash': -0.3,
    'Recession': -0.2,
    'Volatility Spike': 1.5
}
results = calculator.stress_test(returns, stress_scenarios)
```

### 2. PortfolioAnalyzer

Portfolio-level risk analysis and optimization.

#### Initialization
```python
from riskmetrics import PortfolioAnalyzer

portfolio = PortfolioAnalyzer(returns_data, weights=None)
```

**Parameters:**
- `returns_data` (DataFrame): Historical returns data for portfolio assets
- `weights` (array-like): Portfolio weights (default: equal weights)

#### Methods

##### `calculate_portfolio_returns()`
Calculate weighted portfolio returns.

**Returns:**
- `Series`: Portfolio returns

##### `calculate_portfolio_var(confidence_level=0.95)`
Calculate portfolio VaR.

**Parameters:**
- `confidence_level` (float): Confidence level for VaR calculation

**Returns:**
- `float`: Portfolio VaR, or `None` if insufficient data

##### `calculate_portfolio_cvar(confidence_level=0.95)`
Calculate portfolio CVaR.

**Parameters:**
- `confidence_level` (float): Confidence level for CVaR calculation

**Returns:**
- `float`: Portfolio CVaR, or `None` if insufficient data

##### `optimize_portfolio(target_return=None, risk_tolerance=0.5)`
Optimize portfolio weights.

**Parameters:**
- `target_return` (float): Target portfolio return
- `risk_tolerance` (float): Risk tolerance parameter

**Returns:**
- `dict`: Optimization results, or `None` if optimization fails

### 3. CorrelationMatrix

Correlation analysis for financial time series data.

#### Initialization
```python
from riskmetrics import CorrelationMatrix

correlation_analyzer = CorrelationMatrix(data)
```

**Parameters:**
- `data` (DataFrame): Time series data for correlation analysis

#### Methods

##### `calculate_pearson_correlation()`
Calculate Pearson correlation matrix.

**Returns:**
- `DataFrame`: Pearson correlation matrix, or `None` if insufficient data (minimum 30 observations recommended)

##### `calculate_spearman_correlation()`
Calculate Spearman rank correlation matrix.

**Returns:**
- `DataFrame`: Spearman correlation matrix, or `None` if insufficient data (minimum 30 observations recommended)

##### `calculate_rolling_correlation(window=30, method='pearson')`
Calculate rolling correlation between two assets.

**Parameters:**
- `window` (int): Rolling window size
- `method` (str): Correlation method ('pearson' or 'spearman')

**Returns:**
- `Series`: Rolling correlation series, or `None` if insufficient data

##### `find_highly_correlated_pairs(threshold=0.8)`
Find pairs of assets with high correlation.

**Parameters:**
- `threshold` (float): Correlation threshold

**Returns:**
- `list`: List of highly correlated pairs, or `None` if insufficient data

## Important Notes

### Data Requirements
- **Minimum 30 observations** are recommended for statistical significance
- Methods will return `None` if insufficient data is provided
- No warnings are issued when data is insufficient

### Error Handling
- The package silently returns `None` for edge cases instead of raising errors
- This can cause downstream issues if not handled properly
- Always check for `None` returns before using results

### Common Issues
1. **Import Errors**: Make sure all required dependencies are installed
2. **None Returns**: Check for `None` values before using results in calculations
3. **Insufficient Data**: Ensure you have at least 30 data points for reliable results

## Dependencies

- `numpy>=1.21.0`
- `pandas>=1.3.0`
- `scipy>=1.7.0`

## Example Usage

```python
import pandas as pd
import numpy as np
from riskmetrics import RiskCalculator, PortfolioAnalyzer, CorrelationMatrix

# Generate sample data
np.random.seed(42)
dates = pd.date_range('2024-01-01', periods=100, freq='D')
returns_data = pd.DataFrame({
    'AAPL': np.random.normal(0.001, 0.02, 100),
    'GOOGL': np.random.normal(0.001, 0.02, 100),
    'MSFT': np.random.normal(0.001, 0.02, 100)
}, index=dates)

# Risk calculation
calculator = RiskCalculator(confidence_level=0.95)
var = calculator.calculate_var(returns_data['AAPL'])

# Portfolio analysis
portfolio = PortfolioAnalyzer(returns_data)
portfolio_var = portfolio.calculate_portfolio_var()

# Correlation analysis
correlation_analyzer = CorrelationMatrix(returns_data)
corr_matrix = correlation_analyzer.calculate_pearson_correlation()

print(f"VaR: {var}")
print(f"Portfolio VaR: {portfolio_var}")
print(f"Correlation Matrix:\n{corr_matrix}")
```

## Troubleshooting

### Performance Tips

1. **Use appropriate data sizes**: Methods work best with 30+ observations
2. **Handle None returns**: Always check for None before using results
3. **Optimize queries**: For large datasets, consider data sampling
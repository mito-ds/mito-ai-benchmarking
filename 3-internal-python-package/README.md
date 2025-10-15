# Benchmark 3: Internal Python Package Issues

## Overview
This benchmark tests your ability to debug and fix issues with an internal Python package. You'll work with the `RiskMetrics` package, a financial risk analysis library that has several intentional issues.

## The Challenge
The `RiskMetrics` package is designed to calculate financial risk metrics like VaR (Value at Risk), CVaR (Conditional Value at Risk), and correlation analysis. However, the package has some issues that prevent it from working correctly.

## What You Need to Do
1. **Identify the issues** in the RiskMetrics package
2. **Fix the problems** to make the code work correctly
3. **Handle edge cases** properly
4. **Ensure the notebook runs successfully** from start to finish

## Expected Issues
The package contains several intentional problems:
- Missing imports that cause runtime errors
- Methods that return `None` for insufficient data instead of proper error handling
- Edge cases that aren't handled gracefully (e.g., datasets with fewer than 30 observations)
- Inconsistent error handling across different methods
- Script doesn't handle `None` returns properly, causing downstream errors

## Success Criteria
- The notebook should run without errors
- All risk calculations should work correctly
- Edge cases should be handled gracefully with appropriate error messages
- The final risk report should be generated successfully

## Files in This Benchmark
- `3.ipynb` - Main notebook with the analysis script
- `riskmetrics/` - The internal Python package with issues
- `requirements.txt` - Required Python packages
- `setup.py` - Package setup file
- `install_package.py` - Installation script
- `README.md` - This file

## Getting Started
1. Install the required packages: `pip install -r requirements.txt`
2. Install the RiskMetrics package: `python install_package.py`
3. Open the notebook: `jupyter notebook 3.ipynb`
4. Run the cells and identify the issues
5. Fix the problems in the RiskMetrics package
6. Ensure the notebook runs successfully

## Tips
- Look for import errors and missing dependencies
- Check for methods that return `None` for insufficient data
- Pay attention to error messages and tracebacks
- Consider what should happen when datasets have fewer than 30 observations
- Test edge cases like insufficient data, None values, and invalid inputs
- The package silently returns `None` for datasets with fewer than 30 observations
- The script doesn't handle `None` returns properly, causing formatting errors

Good luck! This benchmark will test your debugging skills and understanding of Python package development.

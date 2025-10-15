"""
RiskMetrics - Financial Risk Assessment Package

A comprehensive package for calculating various financial risk metrics including
VaR (Value at Risk), stress testing, and correlation analysis.

Author: Financial Analytics Inc.
Version: 2.1.0
"""

# Import main classes and functions
from .calculator import RiskCalculator
from .portfolio import PortfolioAnalyzer
from .correlation import CorrelationMatrix

# Version information
__version__ = "2.1.0"
__author__ = "Financial Analytics Inc."

# Main exports
__all__ = [
    'RiskCalculator',
    'PortfolioAnalyzer', 
    'CorrelationMatrix'
]

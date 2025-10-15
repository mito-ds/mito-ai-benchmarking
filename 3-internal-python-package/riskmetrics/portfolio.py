"""
Portfolio Analysis Module

Provides portfolio-level risk analysis and optimization functionality.
"""

import numpy as np
import pandas as pd
from .calculator import RiskCalculator

class PortfolioAnalyzer:
    """
    Portfolio-level risk analysis and optimization.
    
    This class provides methods for analyzing portfolio risk,
    calculating portfolio VaR, and performing portfolio optimization.
    """
    
    def __init__(self, returns_data, weights=None):
        """
        Initialize PortfolioAnalyzer.
        
        Args:
            returns_data (DataFrame): Historical returns data for portfolio assets
            weights (array-like): Portfolio weights (default: equal weights)
        """
        self.returns_data = returns_data
        self.n_assets = len(returns_data.columns)
        
        if weights is None:
            self.weights = np.ones(self.n_assets) / self.n_assets
        else:
            self.weights = np.array(weights)
            if len(self.weights) != self.n_assets:
                raise ValueError("Number of weights must match number of assets")
    
    def calculate_portfolio_returns(self):
        """Calculate weighted portfolio returns."""
        return (self.returns_data * self.weights).sum(axis=1)
    
    def calculate_portfolio_var(self, confidence_level=0.95):
        """
        Calculate portfolio VaR.
        
        Args:
            confidence_level (float): Confidence level for VaR calculation
            
        Returns:
            float: Portfolio VaR, or None if insufficient data
        """
        portfolio_returns = self.calculate_portfolio_returns()
        calculator = RiskCalculator(confidence_level)
        return calculator.calculate_var(portfolio_returns)
    
    def calculate_portfolio_cvar(self, confidence_level=0.95):
        """
        Calculate portfolio CVaR.
        
        Args:
            confidence_level (float): Confidence level for CVaR calculation
            
        Returns:
            float: Portfolio CVaR, or None if insufficient data
        """
        portfolio_returns = self.calculate_portfolio_returns()
        calculator = RiskCalculator(confidence_level)
        return calculator.calculate_cvar(portfolio_returns)
    
    def optimize_portfolio(self, target_return=None, risk_tolerance=0.5):
        """
        Optimize portfolio weights.
        
        Args:
            target_return (float): Target portfolio return
            risk_tolerance (float): Risk tolerance parameter
            
        Returns:
            dict: Optimization results
        """
        # Simple mean-variance optimization
        mean_returns = self.returns_data.mean()
        cov_matrix = self.returns_data.cov()
        
        # Calculate optimal weights (simplified)
        inv_cov = np.linalg.inv(cov_matrix)
        ones = np.ones(self.n_assets)
        
        # Optimal weights calculation
        numerator = inv_cov @ mean_returns
        denominator = ones.T @ inv_cov @ mean_returns
        
        if denominator == 0:
            return None
            
        optimal_weights = numerator / denominator
        
        return {
            'weights': optimal_weights,
            'expected_return': np.dot(optimal_weights, mean_returns),
            'expected_risk': np.sqrt(optimal_weights.T @ cov_matrix @ optimal_weights)
        }

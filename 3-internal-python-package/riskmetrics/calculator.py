"""
Risk Calculator Module

Provides core risk calculation functionality including VaR, CVaR, and stress testing.
"""

import numpy as np
import pandas as pd
from scipy import stats
import warnings

class RiskCalculator:
    """
    Main class for calculating financial risk metrics.
    
    This class provides methods for calculating Value at Risk (VaR),
    Conditional Value at Risk (CVaR), and various stress testing scenarios.
    """
    
    def __init__(self, confidence_level=0.95):
        """
        Initialize the RiskCalculator.
        
        Args:
            confidence_level (float): Confidence level for risk calculations (default: 0.95)
        """
        self.confidence_level = confidence_level
        self._validate_confidence_level()
    
    def _validate_confidence_level(self):
        """Validate that confidence level is between 0 and 1."""
        if not 0 < self.confidence_level < 1:
            raise ValueError("Confidence level must be between 0 and 1")
    
    def calculate_var(self, returns, method='historical'):
        """
        Calculate Value at Risk (VaR).
        
        Args:
            returns (array-like): Historical returns data (minimum 30 observations recommended for statistical significance)
            method (str): Method for VaR calculation ('historical', 'parametric', 'monte_carlo')
            
        Returns:
            float: VaR value, or None if insufficient data
        """
        if returns is None or len(returns) == 0:
            return None
            
        returns = np.array(returns)
        
        if len(returns) < 30:
            return None
        
        if method == 'historical':
            return self._historical_var(returns)
        elif method == 'parametric':
            return self._parametric_var(returns)
        elif method == 'monte_carlo':
            return self._monte_carlo_var(returns)
        else:
            raise ValueError(f"Unknown method: {method}")
    
    def _historical_var(self, returns):
        """Calculate VaR using historical simulation method."""
        return np.percentile(returns, (1 - self.confidence_level) * 100)
    
    def _parametric_var(self, returns):
        """Calculate VaR using parametric method (assumes normal distribution)."""
        mean_return = np.mean(returns)
        std_return = np.std(returns)
        z_score = stats.norm.ppf(1 - self.confidence_level)
        return mean_return + z_score * std_return
    
    def _monte_carlo_var(self, returns, n_simulations=10000):
        """Calculate VaR using Monte Carlo simulation."""
        mean_return = np.mean(returns)
        std_return = np.std(returns)
        
        # Generate random returns
        simulated_returns = np.random.normal(mean_return, std_return, n_simulations)
        return np.percentile(simulated_returns, (1 - self.confidence_level) * 100)
    
    def calculate_cvar(self, returns):
        """
        Calculate Conditional Value at Risk (CVaR).
        
        Args:
            returns (array-like): Historical returns data (minimum 30 observations recommended for statistical significance)
            
        Returns:
            float: CVaR value, or None if insufficient data
        """
        if returns is None or len(returns) == 0:
            return None
            
        returns = np.array(returns)
        
        if len(returns) < 30:
            return None
            
        var = self.calculate_var(returns)
        
        # CVaR is the expected value of returns below VaR
        tail_returns = returns[returns <= var]
        return np.mean(tail_returns)
    
    def stress_test(self, returns, stress_scenarios):
        """
        Perform stress testing on portfolio returns.
        
        Args:
            returns (array-like): Historical returns data (minimum 30 observations recommended for statistical significance)
            stress_scenarios (dict): Dictionary of stress scenarios
            
        Returns:
            dict: Results for each stress scenario, or None if insufficient data
        """
        if returns is None or len(returns) == 0:
            return None
            
        returns = np.array(returns)
        
        if len(returns) < 30:
            return None
        results = {}
        
        for scenario_name, stress_factor in stress_scenarios.items():
            stressed_returns = returns * stress_factor
            var = self.calculate_var(stressed_returns)
            cvar = self.calculate_cvar(stressed_returns)
            
            results[scenario_name] = {
                'var': var,
                'cvar': cvar,
                'stress_factor': stress_factor
            }
        
        return results

"""
Correlation Analysis Module

Provides correlation analysis functionality for financial data.
"""

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

class CorrelationMatrix:
    """
    Correlation analysis for financial time series data.
    
    This class provides methods for calculating various types of
    correlations and analyzing correlation dynamics.
    """
    
    def __init__(self, data):
        """
        Initialize CorrelationMatrix.
        
        Args:
            data (DataFrame): Time series data for correlation analysis
        """
        self.data = data
        self.n_assets = len(data.columns)
    
    def calculate_pearson_correlation(self):
        """
        Calculate Pearson correlation matrix.
        
        Returns:
            DataFrame: Pearson correlation matrix, or None if insufficient data (minimum 30 observations recommended)
        """
        if self.data is None or len(self.data) == 0:
            return None
            
        if len(self.data) < 30:
            return None
            
        return self.data.corr(method='pearson')
    
    def calculate_spearman_correlation(self):
        """
        Calculate Spearman rank correlation matrix.
        
        Returns:
            DataFrame: Spearman correlation matrix, or None if insufficient data (minimum 30 observations recommended)
        """
        if self.data is None or len(self.data) == 0:
            return None
            
        if len(self.data) < 30:
            return None
            
        return self.data.corr(method='spearman')
    
    def calculate_rolling_correlation(self, window=30, method='pearson'):
        """
        Calculate rolling correlation between two assets.
        
        Args:
            window (int): Rolling window size
            method (str): Correlation method ('pearson' or 'spearman')
            
        Returns:
            Series: Rolling correlation series
        """
        if self.data is None or len(self.data) == 0:
            return None
            
        if len(self.data.columns) < 2:
            raise ValueError("Need at least 2 assets for correlation calculation")
        
        asset1, asset2 = self.data.columns[0], self.data.columns[1]
        
        if method == 'pearson':
            return self.data[asset1].rolling(window).corr(self.data[asset2])
        elif method == 'spearman':
            # For Spearman, we need to calculate it manually
            rolling_corr = []
            for i in range(len(self.data)):
                if i < window - 1:
                    rolling_corr.append(np.nan)
                else:
                    start_idx = i - window + 1
                    end_idx = i + 1
                    corr, _ = spearmanr(
                        self.data[asset1].iloc[start_idx:end_idx],
                        self.data[asset2].iloc[start_idx:end_idx]
                    )
                    rolling_corr.append(corr)
            return pd.Series(rolling_corr, index=self.data.index)
        else:
            raise ValueError(f"Unknown method: {method}")
    
    def find_highly_correlated_pairs(self, threshold=0.8):
        """
        Find pairs of assets with high correlation.
        
        Args:
            threshold (float): Correlation threshold
            
        Returns:
            list: List of highly correlated pairs, or None if insufficient data
        """
        if self.data is None or len(self.data) == 0:
            return None
            
        if len(self.data) < 30:
            return None
            
        corr_matrix = self.calculate_pearson_correlation()
        if corr_matrix is None:
            return None
            
        highly_correlated = []
        
        for i in range(len(corr_matrix.columns)):
            for j in range(i+1, len(corr_matrix.columns)):
                corr_value = corr_matrix.iloc[i, j]
                if abs(corr_value) >= threshold:
                    highly_correlated.append({
                        'asset1': corr_matrix.columns[i],
                        'asset2': corr_matrix.columns[j],
                        'correlation': corr_value
                    })
        
        return highly_correlated

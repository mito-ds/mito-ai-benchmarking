from setuptools import setup, find_packages

setup(
    name="riskmetrics",
    version="2.1.0",
    author="Financial Analytics Inc.",
    author_email="support@financialanalytics.com",
    description="A comprehensive package for calculating various financial risk metrics",
    long_description="RiskMetrics provides tools for calculating VaR, CVaR, stress testing, and correlation analysis for financial portfolios.",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.3.0",
        "numpy>=1.21.0",
        "scipy>=1.7.0",
    ],
)

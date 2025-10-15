#!/usr/bin/env python3
"""
Installation script for the RiskMetrics package.
This script installs the package in development mode.
"""

import subprocess
import sys
import os

def install_package():
    """Install the RiskMetrics package in development mode."""
    try:
        # Get the directory where this script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Change to the package directory
        os.chdir(script_dir)
        
        # Install the package in development mode
        print("Installing RiskMetrics package in development mode...")
        result = subprocess.run([sys.executable, "-m", "pip", "install", "-e", "."], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ RiskMetrics package installed successfully!")
            print("You can now import it using: from riskmetrics import ...")
        else:
            print("❌ Installation failed!")
            print("Error output:", result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Installation failed with error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = install_package()
    if success:
        print("\n🎉 Setup complete! You can now run the notebook.")
    else:
        print("\n💥 Setup failed! Please check the error messages above.")
        sys.exit(1)

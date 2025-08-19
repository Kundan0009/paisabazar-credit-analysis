#!/usr/bin/env python3
"""
Quick test to verify the notebook will run successfully
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

def test_data_loading():
    """Test if dataset loads correctly"""
    try:
        df = pd.read_csv('dataset-2.csv')
        print(f"✅ Dataset loaded successfully!")
        print(f"   Shape: {df.shape}")
        print(f"   Columns: {len(df.columns)}")
        return df
    except Exception as e:
        print(f"❌ Error loading dataset: {e}")
        return None

def test_basic_analysis(df):
    """Test basic analysis functions"""
    if df is None:
        return False
    
    try:
        # Basic info
        print(f"✅ Dataset info accessible")
        print(f"   Missing values: {df.isnull().sum().sum()}")
        print(f"   Duplicates: {df.duplicated().sum()}")
        
        # Target variable
        if 'Credit_Score' in df.columns:
            print(f"✅ Target variable found: Credit_Score")
            print(f"   Classes: {df['Credit_Score'].unique()}")
        else:
            print(f"❌ Target variable 'Credit_Score' not found")
            
        return True
    except Exception as e:
        print(f"❌ Error in basic analysis: {e}")
        return False

def test_visualization():
    """Test if visualization libraries work"""
    try:
        plt.figure(figsize=(6, 4))
        plt.plot([1, 2, 3], [1, 4, 2])
        plt.title('Test Plot')
        plt.close()  # Don't display, just test
        print("✅ Matplotlib working")
        
        # Test seaborn
        sns.set_style("whitegrid")
        print("✅ Seaborn working")
        return True
    except Exception as e:
        print(f"❌ Visualization error: {e}")
        return False

if __name__ == "__main__":
    print("🔍 Testing Paisabazaar Credit Score Analysis Setup...")
    print("=" * 50)
    
    # Test data loading
    df = test_data_loading()
    
    # Test basic analysis
    analysis_ok = test_basic_analysis(df)
    
    # Test visualization
    viz_ok = test_visualization()
    
    print("=" * 50)
    if df is not None and analysis_ok and viz_ok:
        print("🎉 All tests passed! The notebook should run successfully.")
        print("\n📋 Next steps:")
        print("1. Open Paisabazaar_Credit_Score_Analysis.ipynb in Jupyter")
        print("2. Run all cells sequentially")
        print("3. Review the generated visualizations and insights")
    else:
        print("⚠️  Some issues detected. Please check the errors above.")
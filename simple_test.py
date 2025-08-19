import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Testing Paisabazaar Credit Score Analysis Setup...")
print("=" * 50)

# Test data loading
try:
    df = pd.read_csv('dataset-2.csv')
    print("SUCCESS: Dataset loaded!")
    print(f"Shape: {df.shape}")
    print(f"Columns: {len(df.columns)}")
    
    # Check target variable
    if 'Credit_Score' in df.columns:
        print("SUCCESS: Target variable 'Credit_Score' found")
        print(f"Classes: {df['Credit_Score'].unique()}")
    
    # Check for missing values
    missing = df.isnull().sum().sum()
    print(f"Missing values: {missing}")
    
    # Test basic visualization
    plt.figure(figsize=(6, 4))
    plt.plot([1, 2, 3], [1, 4, 2])
    plt.close()
    print("SUCCESS: Matplotlib working")
    
    print("=" * 50)
    print("ALL TESTS PASSED! The notebook should run successfully.")
    
except Exception as e:
    print(f"ERROR: {e}")
    print("Please check if dataset-2.csv is in the correct location.")
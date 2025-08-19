import pandas as pd
import numpy as np

print("Testing Paisabazaar Credit Score Analysis Setup...")
print("=" * 50)

try:
    df = pd.read_csv('dataset-2.csv')
    print("SUCCESS: Dataset loaded!")
    print(f"Shape: {df.shape}")
    print(f"Columns: {len(df.columns)}")
    
    if 'Credit_Score' in df.columns:
        print("SUCCESS: Target variable 'Credit_Score' found")
        print(f"Classes: {df['Credit_Score'].unique()}")
    
    missing = df.isnull().sum().sum()
    print(f"Missing values: {missing}")
    
    print("=" * 50)
    print("BASIC TESTS PASSED! Dataset is ready.")
    print("Note: Install matplotlib and seaborn for full notebook functionality.")
    
except Exception as e:
    print(f"ERROR: {e}")
    print("Please check if dataset-2.csv is in the correct location.")
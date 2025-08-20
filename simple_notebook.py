# Simple ML Model without GridSearchCV for Windows compatibility
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load data
df = pd.read_csv('dataset-2.csv')
print(f"Dataset shape: {df.shape}")

# Simple feature selection
features = ['Age', 'Annual_Income', 'Credit_Utilization_Ratio', 'Num_of_Delayed_Payment', 'Credit_History_Age']
X = df[features]
y = df['Credit_Score']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Random Forest (no parallel processing)
print("\nTraining Random Forest...")
rf = RandomForestClassifier(n_estimators=50, max_depth=10, random_state=42)
rf.fit(X_train, y_train)
rf_pred = rf.predict(X_test)
rf_acc = accuracy_score(y_test, rf_pred)
print(f"Random Forest Accuracy: {rf_acc:.4f}")

# Logistic Regression
print("\nTraining Logistic Regression...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

lr = LogisticRegression(random_state=42, max_iter=500)
lr.fit(X_train_scaled, y_train)
lr_pred = lr.predict(X_test_scaled)
lr_acc = accuracy_score(y_test, lr_pred)
print(f"Logistic Regression Accuracy: {lr_acc:.4f}")

# Save best model
if rf_acc > lr_acc:
    joblib.dump(rf, 'best_model.pkl')
    print(f"\nRandom Forest saved as best model with {rf_acc:.4f} accuracy")
else:
    joblib.dump(lr, 'best_model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    print(f"\nLogistic Regression saved as best model with {lr_acc:.4f} accuracy")

print("\nModel training completed successfully!")
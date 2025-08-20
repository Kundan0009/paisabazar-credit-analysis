import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

# Load data
print("Loading dataset...")
df = pd.read_csv('dataset-2.csv')
print(f"Dataset shape: {df.shape}")

# Basic analysis
print("\nCredit Score Distribution:")
print(df['Credit_Score'].value_counts())

# Feature selection
features = ['Age', 'Annual_Income', 'Credit_Utilization_Ratio', 'Num_of_Delayed_Payment', 'Credit_History_Age']
X = df[features]
y = df['Credit_Score']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print(f"\nTraining set: {X_train.shape}")
print(f"Test set: {X_test.shape}")

# Random Forest Model
print("\nTraining Random Forest...")
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_pred = rf.predict(X_test)
rf_acc = accuracy_score(y_test, rf_pred)
print(f"Random Forest Accuracy: {rf_acc:.4f}")

# Feature importance
print("\nFeature Importance:")
for feat, imp in zip(features, rf.feature_importances_):
    print(f"{feat}: {imp:.4f}")

# Logistic Regression Model
print("\nTraining Logistic Regression...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

lr = LogisticRegression(random_state=42, max_iter=1000)
lr.fit(X_train_scaled, y_train)
lr_pred = lr.predict(X_test_scaled)
lr_acc = accuracy_score(y_test, lr_pred)
print(f"Logistic Regression Accuracy: {lr_acc:.4f}")

# Model comparison
print(f"\nModel Comparison:")
print(f"Random Forest: {rf_acc:.4f}")
print(f"Logistic Regression: {lr_acc:.4f}")

# Best model
best_model = "Random Forest" if rf_acc > lr_acc else "Logistic Regression"
best_acc = max(rf_acc, lr_acc)
print(f"\nBest Model: {best_model} with {best_acc:.4f} accuracy")

print("\nAnalysis completed successfully!")
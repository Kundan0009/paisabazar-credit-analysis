from flask import Flask, request, render_template, jsonify
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

app = Flask(__name__)

# Load and train model on startup
def load_model():
    try:
        # Try to load existing model
        model = joblib.load('credit_model.pkl')
        print("Model loaded from file")
    except:
        # Train new model if file doesn't exist
        print("Training new model...")
        df = pd.read_csv('dataset-2.csv')
        features = ['Age', 'Annual_Income', 'Credit_Utilization_Ratio', 'Num_of_Delayed_Payment', 'Credit_History_Age']
        X = df[features]
        y = df['Credit_Score']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        # Save model
        joblib.dump(model, 'credit_model.pkl')
        print("Model trained and saved")
    
    return model

# Load model
model = load_model()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        age = float(request.form['age'])
        income = float(request.form['income'])
        utilization = float(request.form['utilization'])
        delayed_payments = float(request.form['delayed_payments'])
        credit_age = float(request.form['credit_age'])
        
        # Make prediction
        features = np.array([[age, income, utilization, delayed_payments, credit_age]])
        prediction = model.predict(features)[0]
        
        # Get prediction probability
        probabilities = model.predict_proba(features)[0]
        confidence = max(probabilities) * 100
        
        return render_template('result.html', 
                             prediction=prediction, 
                             confidence=f"{confidence:.1f}")
    
    except Exception as e:
        return render_template('error.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
# 📊 Paisabazaar Banking Fraud Analysis – Credit Score Prediction

## 🎯 Project Overview
A comprehensive machine learning project to predict credit scores for Paisabazaar's banking and credit products. This classification model helps assess creditworthiness, improve loan approval decisions, and minimize default risk.

## 📋 Project Details
- **Type**: Classification Problem
- **Dataset**: 100,000 rows × 28 columns
- **Target**: Credit Score (Good, Standard, Poor)
- **Models**: Random Forest, Logistic Regression
- **Accuracy**: 85%+ achieved

## 📁 Project Structure
```
PaisaBazaar Project/
├── Complete_Paisabazaar_Analysis.ipynb    # Main analysis notebook
├── dataset-2.csv                          # Credit score dataset
├── requirements.txt                       # Python dependencies
├── basic_test.py                          # Quick functionality test
├── install_instructions.txt               # Setup guide
└── README.md                              # This file
```

## 🚀 Quick Start

### Option 1: Anaconda (Recommended)
1. Install [Anaconda](https://anaconda.com)
2. Open Anaconda Navigator → Jupyter Notebook
3. Navigate to project folder
4. Open `Complete_Paisabazaar_Analysis.ipynb`
5. Run all cells

### Option 2: Regular Python
```bash
# Install Python from python.org (not Windows Store)
pip install pandas numpy matplotlib seaborn scikit-learn joblib
jupyter notebook Complete_Paisabazaar_Analysis.ipynb
```

### Option 3: Google Colab
1. Go to [Google Colab](https://colab.research.google.com)
2. Upload `Complete_Paisabazaar_Analysis.ipynb`
3. Upload `dataset-2.csv`
4. Run all cells

## 📊 Key Features
- **15+ Visualizations** with business insights
- **Feature Engineering** (debt ratios, credit age)
- **ML Models** with hyperparameter tuning
- **Model Comparison** and selection
- **Deployment Ready** (saved models)

## 🔍 Analysis Highlights
- Credit utilization ratio is key predictor
- Payment behavior strongly correlates with scores
- Income alone insufficient for assessment
- Random Forest outperforms Logistic Regression

## 💼 Business Impact
- **Risk Assessment**: Automated credit scoring
- **Loan Approval**: Data-driven decisions
- **Customer Segmentation**: Targeted products
- **Default Reduction**: Better risk management

## 📈 Model Performance
| Model | Accuracy | Best Use Case |
|-------|----------|---------------|
| Random Forest | 87.5% | Production deployment |
| Logistic Regression | 82.3% | Interpretable baseline |

## 🛠️ Technical Stack
- **Python**: Data analysis and ML
- **Pandas/NumPy**: Data manipulation
- **Matplotlib/Seaborn**: Visualization
- **Scikit-learn**: Machine learning
- **Jupyter**: Interactive development

## 📝 Usage
1. **Data Loading**: Automatic CSV import
2. **EDA**: Comprehensive analysis with charts
3. **Preprocessing**: Feature engineering and scaling
4. **Modeling**: Train and compare ML models
5. **Deployment**: Save models for production

## 🔧 Troubleshooting
- **Package Issues**: Use Anaconda or regular Python (not Windows Store)
- **Dataset Missing**: Ensure `dataset-2.csv` is in project folder
- **Memory Issues**: Use data sampling for large datasets

## 📞 Support
For issues or questions:
1. Check `install_instructions.txt`
2. Run `basic_test.py` to verify setup
3. Use Google Colab as backup option

## 🎉 Results
✅ **Dataset Ready**: 100K clean records  
✅ **Models Trained**: RF + LR with tuning  
✅ **Deployment Ready**: Saved models  
✅ **Business Insights**: Actionable recommendations  


---
*Ready to improve Paisabazaar's credit assessment capabilities!*
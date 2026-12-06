# 🧾 Invoice Intelligent System using ML

### Freight Cost Prediction with Machine Learning + Streamlit

> An end-to-end ML system that predicts freight cost from invoice / purchase data and shows results in an interactive Streamlit dashboard.

---

## 📸 Project Screenshots

<img width="1340" height="847" alt="Screenshot 2026-12-06 095620" src="https://github.com/user-attachments/assets/c18ad5f1-5f55-4fe2-8bbb-54c83fc4f45c" />


---

## 🚀 What This Project Does

- Cleans and processes raw invoice / purchase data
- Trains ML models to predict `Freight Cost`
- Compares multiple models and picks the best one
- Provides a Streamlit web app to predict freight cost in real-time
- Helps businesses estimate shipping cost before placing orders

## 🧠 ML Pipeline

1. **Data Processing** - `freight_cost_prediction/data_processing.py`
   - Cleaning, handling missing values, feature engineering

2. **Modeling & Evaluation** - `freight_cost_prediction/modeling_evaluation.py`
   - Trained & compared Regression models

3. **Training** - `freight_cost_prediction/train.py`
   - Final training + saving best model

4. **Inference** - `inferencing/predict_freight_cost.py`
   - Load model and predict for new data

**Best Model Performance:**
- **R² Score: ~0.97**
- Best model saved as `models/best_freight_model.pkl`

## 🛠️ Tech Stack

- **Python**
- **Pandas, NumPy, Scikit-Learn**
- **Streamlit** - Web App
- **Jupyter Notebook** - EDA & Experiments

## 📁 Project Structure

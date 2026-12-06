# app.py
import streamlit as st
from inferencing.predict_freight_cost import predict

st.title("🚢 Freight Cost Prediction - Invoice Intelligent System")
st.write("Enter Quantity and Dollars to predict Freight Cost")

qty = st.number_input("Quantity", value=10)
dollars = st.number_input("Dollars", value=1000)

if st.button("Predict Freight"):
    result = predict(qty, dollars)
    st.success(f"Predicted Freight Cost: ₹ {result:.2f}")
    st.info("Model: Linear Regression | R2 Score: 97.00%")
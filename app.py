import streamlit as st
import numpy as np
from prediction import predict

st.title('Medical Insurance Cost Predictor')
st.markdown('Predict annual medical insurance cost based on patient characteristics')

st.header("Patient Information")

col1, col2 = st.columns(2)

with col1:
    st.text("Demographics")
    age = st.slider('Age', 18, 65, 35)
    income = st.slider('Annual Income ($)', 20000, 150000, 50000)
    bmi = st.slider('BMI', 15.0, 40.0, 25.0, 0.1)

with col2:
    st.text("Health Information")
    smoker = st.selectbox('Smoker', ['No', 'Yes'])
    risk_score = st.slider('Risk Score (0-10)', 0, 10, 3)
    chronic_count = st.slider('Number of Chronic Conditions', 0, 5, 1)

# Convert smoker to encoded value
smoker_encoded = 1 if smoker == 'Yes' else 0

# Create input array
input_features = [age, income, bmi, smoker_encoded, risk_score, chronic_count]

# Display selected values
st.text('')
st.subheader("Selected Values:")
st.write(f"Age: {age}, Income: ${income:,.0f}, BMI: {bmi}")
st.write(f"Smoker: {smoker}, Risk Score: {risk_score}, Chronic Conditions: {chronic_count}")

st.text('')
if st.button("Predict Insurance Cost"):
    try:
        result = predict(input_features)
        st.success(f"Predicted Annual Medical Cost: ${result:,.2f}")
    except Exception as e:
        st.error(f"Error: {str(e)}")
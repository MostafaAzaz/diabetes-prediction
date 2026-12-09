import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Diabetes Prediction", page_icon="🩺")
st.title("🩺 Diabetes Prediction App")

model = joblib.load("diabetes_model.pkl")

gender = st.selectbox("Gender", ["Female", "Male", "Other"])
age = st.number_input("Age", min_value=0.0, max_value=120.0, value=35.0, step=1.0)
hypertension = st.selectbox("Hypertension", [0, 1])
heart_disease = st.selectbox("Heart Disease", [0, 1])
smoking_history = st.selectbox(
    "Smoking History",
    ["never", "No Info", "current", "former", "ever", "not current"]
)
bmi = st.number_input("BMI", min_value=10.0, max_value=95.0, value=25.0, step=0.1)
hba1c = st.number_input("HbA1c Level", min_value=3.0, max_value=15.0, value=5.5, step=0.1)
glucose = st.number_input("Blood Glucose Level", min_value=50, max_value=400, value=120, step=1)

if st.button("Predict"):
    input_df = pd.DataFrame([{
        "gender": gender,
        "age": age,
        "hypertension": hypertension,
        "heart_disease": heart_disease,
        "smoking_history": smoking_history,
        "bmi": bmi,
        "HbA1c_level": hba1c,
        "blood_glucose_level": glucose
    }])

    pred = model.predict(input_df)[0]
    prob = model.predict_proba(input_df)[0][1]

    if pred == 1:
        st.error(f"High risk of diabetes ({prob:.1%})")
    else:
        st.success(f"Low risk of diabetes ({prob:.1%})")

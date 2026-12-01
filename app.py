
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("student_result_model.joblib")

# Application title
st.title("Student Result Prediction System")

st.write(
    "Enter the student's academic details "
    "to predict the final result."
)

# User input
study_hours = st.number_input(
    "Study Hours",
    min_value=0.0,
    max_value=24.0,
    value=5.0
)

attendance = st.number_input(
    "Attendance (%)",
    min_value=0.0,
    max_value=100.0,
    value=75.0
)

assignment_score = st.number_input(
    "Assignment Score",
    min_value=0.0,
    max_value=100.0,
    value=70.0
)

cgpa = st.number_input(
    "Previous CGPA",
    min_value=0.0,
    max_value=10.0,
    value=7.0
)

# Prediction
if st.button("Predict Result"):

    input_data = pd.DataFrame([{
        "Study_Hours": study_hours,
        "Attendance": attendance,
        "Assignment_Score": assignment_score,
        "CGPA_3": cgpa
    }])

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Student Result: {prediction[0]}"
    )

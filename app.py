import streamlit as st
import requests

st.set_page_config(page_title="Loan Approval Predictor", layout="centered")

st.title("🏦 Loan Approval Predictor")
st.write("AI-powered loan approval prediction — deployed on AWS Lambda + API Gateway")

API_URL = "https://umihka9sng.execute-api.ap-south-1.amazonaws.com/prod/predict"

with st.form("loan_form"):
    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        married = st.selectbox("Married", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
        education = st.selectbox("Education", ["Graduate", "Not Graduate"])
        self_employed = st.selectbox("Self Employed", ["Yes", "No"])

    with col2:
        applicant_income = st.number_input("Applicant Income", min_value=0, value=5000)
        coapplicant_income = st.number_input("Coapplicant Income", min_value=0, value=0)
        loan_amount = st.number_input("Loan Amount (in thousands)", min_value=0, value=150)
        loan_term = st.selectbox("Loan Amount Term (days)", [360, 180, 240, 120, 60])
        credit_history = st.selectbox("Credit History", [1.0, 0.0])
        property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

    submitted = st.form_submit_button("Predict")

if submitted:
    payload = {
        "Gender": gender,
        "Married": married,
        "Dependents": dependents,
        "Education": education,
        "Self_Employed": self_employed,
        "ApplicantIncome": applicant_income,
        "CoapplicantIncome": coapplicant_income,
        "LoanAmount": loan_amount,
        "Loan_Amount_Term": loan_term,
        "Credit_History": credit_history,
        "Property_Area": property_area
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=15)
        result = response.json()

        if "prediction" in result:
            confidence = max(result["probability"]) * 100
            if result["prediction"] == "1":
                st.success(f"✅ Loan Likely Approved (confidence: {confidence:.1f}%)")
            else:
                st.error(f"❌ Loan Likely Not Approved (confidence: {confidence:.1f}%)")
        else:
            st.warning(f"API Error: {result.get('error', 'Unknown error')}")

    except Exception as e:
        st.error(f"Could not reach API: {e}")

st.divider()
st.caption("Built with Python, Scikit-learn, AWS Lambda, API Gateway, S3, and Streamlit.")

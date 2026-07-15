import streamlit as st

from src.predict import predict_single


st.set_page_config(page_title="Churn Prediction", layout="centered")
st.title("Customer Churn Prediction")

st.markdown("Enter a customer's details below to get a churn probability.")

with st.form("input_form"):
    credit = st.slider("Credit Score", 300, 900, 650)
    geography = st.selectbox("Geography", ["France", "Spain", "Germany"])
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.slider("Age", 18, 100, 40)
    tenure = st.slider("Tenure (years)", 0, 10, 3)
    balance = st.number_input("Balance", min_value=0.0, value=0.0, step=0.01, format="%.2f")
    num_products = st.selectbox("Number of Products", [1, 2, 3, 4])
    has_cr_card = st.checkbox("Has Credit Card", value=True)
    is_active = st.checkbox("Is Active Member", value=True)
    salary = st.number_input("Estimated Salary", min_value=0.0, value=50000.0, step=0.01, format="%.2f")
    submitted = st.form_submit_button("Predict")

if submitted:
    record = {
        "RowNumber": 1,
        "CustomerId": 0,
        "Surname": "streamlit_user",
        "CreditScore": int(credit),
        "Geography": geography,
        "Gender": gender,
        "Age": int(age),
        "Tenure": int(tenure),
        "Balance": float(balance),
        "NumOfProducts": int(num_products),
        "HasCrCard": 1 if has_cr_card else 0,
        "IsActiveMember": 1 if is_active else 0,
        "EstimatedSalary": float(salary),
    }

    with st.spinner("Running model..."):
        try:
            result = predict_single(record)
        except Exception as exc:
            st.error(f"Prediction failed: {exc}")
        else:
            st.metric("Churn probability", f"{result['churn_probability']:.4f}")
            st.write("**Will churn:**", "Yes" if result["will_churn"] else "No")

    st.write("---")
    st.write("Input record:")
    st.json(record)

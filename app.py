import streamlit as st
import pickle
import numpy as np

# Load model and columns
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

st.title("Customer Churn Prediction")

# User inputs (keep it simple)
tenure = st.number_input("Tenure (months)", 0, 72, 12)
monthly = st.number_input("Monthly Charges", 0.0, 200.0, 70.0)

contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
payment = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])

if st.button("Predict"):
    
    # Create full input array with zeros
    input_data = np.zeros(len(columns))
    
    # Convert to dictionary for easy mapping
    input_dict = dict(zip(columns, input_data))
    
    # Fill basic values
    input_dict["tenure"] = tenure
    input_dict["MonthlyCharges"] = monthly
    input_dict["TotalCharges"] = tenure * monthly
    
    # Contract encoding
    if contract == "One year":
        input_dict["Contract_One year"] = 1
    elif contract == "Two year":
        input_dict["Contract_Two year"] = 1

    # Internet encoding
    if internet == "Fiber optic":
        input_dict["InternetService_Fiber optic"] = 1

    # Payment encoding
    if payment == "Electronic check":
        input_dict["PaymentMethod_Electronic check"] = 1

    # Convert back to array
    final_input = np.array(list(input_dict.values())).reshape(1, -1)

    prediction = model.predict(final_input)

    if prediction[0] == 1:
        st.error("Customer likely to churn ❌")
    else:
        st.success("Customer will stay ✅")
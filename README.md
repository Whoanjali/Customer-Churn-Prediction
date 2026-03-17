🚀 Customer Churn Prediction using Machine Learning


📌 Problem Statement

The goal of this project is to predict whether a customer will churn (leave the service) based on their usage patterns and demographic data.

📊 Dataset

* Telco Customer Churn Dataset
* Contains customer details like tenure, charges, contract type, internet service, and payment method.

⚙️ Tech Stack

* Python
* Pandas
* Scikit-learn
* Streamlit

🤖 Models Used

* Logistic Regression
* Random Forest Classifier

📈 Results

* Achieved ~78% accuracy
* Improved model performance using class balancing
* Compared multiple models and selected the best-performing one

🔍 Key Insights

* Customers with higher monthly and total charges are more likely to churn
* Customers with shorter tenure show higher churn probability
* Long-term contracts significantly reduce churn
* Customers using electronic check payment methods are more likely to churn
* Internet service type (Fiber optic) influences churn behavior

🖥️ Application (Streamlit UI)

The project includes an interactive web application where users can input customer details and get real-time churn predictions.

▶️ How to Run

pip install pandas scikit-learn streamlit
streamlit run app.py

📁 Project Structure

Customer-Churn/
│── data/
│── notebook.ipynb
│── app.py
│── model.pkl
│── README.md

📸 Screenshots

🔹 Streamlit Application

![alt text](image.png)


🔹 Model Evaluation

![alt text](images/confusion_matrix.png)



<<<<<<< HEAD
# 🏦 Explainable AI-Based Credit Risk Assessment and Credit Approval Prediction System

An AI-powered Credit Risk Assessment System built using **Python, Machine Learning, Streamlit, and SHAP (Explainable AI)**. The application predicts credit approval outcomes, calculates risk scores, and explains the factors influencing each prediction.

The system provides an interactive dashboard with user authentication, individual and bulk predictions, prediction history, analytics, and administrative controls.

## ✨ Key Features

### 🤖 Machine Learning
- Random Forest Classifier for credit approval prediction.
- Automated data preprocessing.
- Missing-value handling using median and mode imputation.
- StandardScaler for numerical features.
- OneHotEncoder for categorical features.
- Prediction probability and risk score (0–100).
- Model training and evaluation pipeline.

### 🧠 Explainable AI (SHAP)
- SHAP-based model explanations.
- Feature importance analysis.
- Individual prediction explanations.
- Visualization of factors influencing model predictions.
- Improved transparency and interpretability.

### 🔐 User Authentication
- User registration and login.
- Role-based access control.
- Separate Admin and Regular User access.
- User profile management.
- Email update functionality.
- Password change functionality.

### 📊 Prediction System
- Individual credit approval prediction.
- Bulk prediction through CSV uploads.
- Downloadable prediction results.
- Prediction history.
- Risk score calculation.

### 📈 Analytics Dashboard
- Prediction statistics.
- Approval and rejection analysis.
- Risk score distribution.
- Income and loan amount analysis.
- Interactive data visualizations.
- Exploratory Data Analysis (EDA).

### 🛡️ Admin Dashboard
- System overview and KPIs.
- User management.
- Prediction monitoring.
- Advanced analytics.
- Data export and database management.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| Machine Learning | Scikit-learn |
| ML Algorithm | Random Forest Classifier |
| Explainable AI | SHAP |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | SQLite |
| Model Serialization | Joblib |
| Development Tools | VS Code, Git, GitHub |

## 📂 Project Structure

```text
Credit-Risk-Assessment/
│
├── app.py
├── main.py
├── database.py
├── preprocessing.py
├── train_model.py
├── eda.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── loan_data.csv
│
├── models/
│   └── credit_model.pkl
│
├── database/
│   └── credit_risk.db
│
├── pages_app/
│   ├── __init__.py
│   ├── auth.py
│   ├── home.py
│   ├── predict.py
│   ├── bulk_predict.py
│   ├── history.py
│   ├── analytics.py
│   ├── eda_page.py
│   ├── profile.py
│   └── admin.py
│
└── style.css
```

**Note:** The SQLite database is generated automatically by the application. Do not upload your local database containing user accounts or prediction records.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
https://github.com/krihna7/Credit-Risk-Assessment-System
```

### 2. Navigate to the Project Directory

```bash
cd Credit-Risk-Assessment-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Train the Machine Learning Model

```bash
python train_model.py
```

The training script:
- Loads the dataset from `data/loan_data.csv`.
- Performs preprocessing.
- Splits the data into training and testing sets.
- Trains a Random Forest Classifier.
- Evaluates model performance.
- Saves the trained model to `models/credit_model.pkl`.

### 6. Run the Application

```bash
streamlit run app.py
```

### 7. Open the Application

Open your browser and visit:

```text
http://localhost:8501
```

## 📊 Dataset Information

The project uses a loan approval dataset containing **614 records and 13 columns**.

The dataset includes applicant information, financial details, credit history, property area, and loan approval status.

### Input Features

| Feature | Description |
|---|---|
| Gender | Applicant gender |
| Married | Marital status |
| Dependents | Number of dependents |
| Education | Education level |
| Self_Employed | Employment status |
| ApplicantIncome | Applicant income |
| CoapplicantIncome | Co-applicant income |
| LoanAmount | Requested loan amount |
| Loan_Amount_Term | Loan repayment term |
| Credit_History | Credit history indicator |
| Property_Area | Urban, Semiurban, or Rural |

**Target Variable:** `Loan_Status`

- Y – Approved
- N – Rejected

## ⚙️ Machine Learning Workflow

```text
Dataset
   |
   v
Data Cleaning
   |
   v
Feature Selection
   |
   v
Missing Value Handling
   |
   v
Feature Encoding & Scaling
   |
   v
Train-Test Split
   |
   v
Random Forest Classifier
   |
   v
Model Evaluation
   |
   v
Prediction
   |
   v
SHAP Explanation
   |
   v
Risk Assessment & Visualization
```

### Model Configuration

- Algorithm: Random Forest Classifier
- Number of Estimators: 200
- Maximum Depth: 10
- Class Weight: Balanced
- Random State: 42
- Test Size: 20%

The model training script displays accuracy and classification metrics after training. Actual performance should be verified using the generated evaluation results.

## 🖥️ Application Modules

| Module | Functionality |
|---|---|
| Home | Dashboard and overview |
| Predict | Individual credit prediction |
| Bulk Predict | Multiple predictions through CSV |
| EDA | Dataset exploration |
| History | Previous prediction records |
| Analytics | Interactive analytical dashboard |
| Profile | User account management |
| Admin Panel | Administrative controls |

## 🔒 Security and Data Privacy

- User authentication.
- Role-based access control.
- Parameterized SQL queries.
- Password hashing.
- User-specific prediction history.

For public deployment, replace default credentials, use a stronger password-hashing algorithm such as bcrypt or Argon2, and configure appropriate database and secret management.

Do not upload personal user records, passwords, API keys, or private database files to GitHub.

## 🔮 Future Enhancements

- Integration of XGBoost and other advanced ML algorithms.
- Improved credit scoring methodology.
- More comprehensive SHAP visualizations.
- Cloud database integration.
- REST API integration using FastAPI.
- Docker-based deployment.
- Model monitoring and performance tracking.
- Improved security and production deployment.

## 🎯 Project Objectives

1. Develop a machine learning-based credit approval prediction system.
2. Assess applicant risk using financial and personal information.
3. Improve model transparency using Explainable AI.
4. Provide understandable explanations for individual predictions.
5. Develop an interactive platform for prediction and analytics.
6. Maintain prediction history and administrative management.

## ⚠️ Disclaimer

This project is developed for educational and portfolio purposes. Predictions are generated using a machine learning model trained on historical data and should not be considered actual financial advice or used as the sole basis for real-world credit decisions.

## 👨‍💻 Author

**Krishna Chakrawar**

- GitHub: [@krihna7](https://github.com/krihna7)
- LinkedIn: [Krishna Chakrawar](https://www.linkedin.com/in/krishna-chakrawar-9016ab309/)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, Machine Learning, Streamlit, and Explainable AI.**
=======
# Credit_Risk_Assessment-Mini-Project-
>>>>>>> origin/main

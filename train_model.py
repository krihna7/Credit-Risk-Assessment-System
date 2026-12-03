import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

DATA_PATH = "data/loan_data.csv"
MODEL_FOLDER = "models"
MODEL_PATH = os.path.join(MODEL_FOLDER, "credit_model.pkl")

FEATURE_COLUMNS = [
    "Gender", "Married", "Dependents", "Education",
    "Self_Employed", "ApplicantIncome", "CoapplicantIncome",
    "LoanAmount", "Loan_Amount_Term", "Credit_History", "Property_Area"
]
TARGET_COLUMN = "Loan_Status"

NUMERICAL_COLS = [
    "ApplicantIncome", "CoapplicantIncome",
    "LoanAmount", "Loan_Amount_Term", "Credit_History"
]
CATEGORICAL_COLS = [
    "Gender", "Married", "Dependents",
    "Education", "Self_Employed", "Property_Area"
]


def train_model():
    os.makedirs(MODEL_FOLDER, exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    df = df.drop(columns=["Loan_ID"], errors="ignore")
    df = df.drop_duplicates()

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    target_encoder = LabelEncoder()
    y_encoded = target_encoder.fit_transform(y.astype(str))

    numerical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
    ])

    preprocessor = ColumnTransformer([
        ("num", numerical_pipeline, NUMERICAL_COLS),
        ("cat", categorical_pipeline, CATEGORICAL_COLS)
    ])

    model_pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(
            n_estimators=200,
            max_depth=10,
            random_state=42,
            class_weight="balanced"
        ))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
    )

    model_pipeline.fit(X_train, y_train)
    y_pred = model_pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"Accuracy: {accuracy * 100:.2f}%")
    print(classification_report(y_test, y_pred, target_names=target_encoder.classes_, zero_division=0))

    model_package = {
        "model": model_pipeline,
        "target_encoder": target_encoder,
        "feature_columns": FEATURE_COLUMNS,
        "numerical_cols": NUMERICAL_COLS,
        "categorical_cols": CATEGORICAL_COLS,
        "accuracy": accuracy
    }

    joblib.dump(model_package, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")
    return model_package


if __name__ == "__main__":
    train_model()

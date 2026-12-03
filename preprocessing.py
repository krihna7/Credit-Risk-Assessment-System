import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder


# ============================================================
# LOAD DATASET
# ============================================================

def load_dataset(file_path):

    try:
        df = pd.read_csv(file_path)

        return df

    except Exception as e:

        raise Exception(
            f"Unable to load dataset: {e}"
        )


# ============================================================
# BASIC DATA CLEANING
# ============================================================

def clean_dataset(df):

    # Create a copy
    data = df.copy()

    # Remove duplicate rows
    data = data.drop_duplicates()

    # Replace infinite values
    data = data.replace(
        [np.inf, -np.inf],
        np.nan
    )

    # Fill numerical missing values
    numerical_columns = data.select_dtypes(
        include=np.number
    ).columns

    for column in numerical_columns:

        data[column] = data[column].fillna(
            data[column].median()
        )

    # Fill categorical missing values
    categorical_columns = data.select_dtypes(
        exclude=np.number
    ).columns

    for column in categorical_columns:

        if not data[column].mode().empty:

            data[column] = data[column].fillna(
                data[column].mode()[0]
            )

        else:

            data[column] = data[column].fillna(
                "Unknown"
            )

    return data


# ============================================================
# FIND TARGET COLUMN
# ============================================================

def find_target_column(df):

    possible_targets = [

        "target",
        "Target",
        "credit_risk",
        "Credit_Risk",
        "credit_risk",
        "credit",
        "Credit",
        "approval",
        "Approval",
        "loan_approval",
        "Loan_Approval",
        "class",
        "Class",
        "status",
        "Status"

    ]

    for column in possible_targets:

        if column in df.columns:

            return column

    return None


# ============================================================
# ENCODE CATEGORICAL COLUMNS
# ============================================================

def encode_categorical_columns(
        df,
        target_column=None
):

    data = df.copy()

    encoders = {}

    categorical_columns = data.select_dtypes(
        include=["object", "category", "bool"]
    ).columns

    for column in categorical_columns:

        # Do not encode target here
        # because it is handled separately

        if column == target_column:
            continue

        encoder = LabelEncoder()

        data[column] = encoder.fit_transform(
            data[column].astype(str)
        )

        encoders[column] = encoder

    return data, encoders


# ============================================================
# ENCODE TARGET COLUMN
# ============================================================

def encode_target(
        df,
        target_column
):

    data = df.copy()

    encoder = LabelEncoder()

    data[target_column] = encoder.fit_transform(
        data[target_column].astype(str)
    )

    return data, encoder


# ============================================================
# PREPARE DATA FOR MACHINE LEARNING
# ============================================================

def prepare_ml_data(
        df,
        target_column
):

    # Clean dataset
    data = clean_dataset(df)

    # Separate target
    X = data.drop(
        columns=[target_column]
    )

    y = data[target_column]

    # Encode categorical features
    X, feature_encoders = encode_categorical_columns(
        X
    )

    # Encode target
    target_encoder = LabelEncoder()

    y = target_encoder.fit_transform(
        y.astype(str)
    )

    # Convert to DataFrame
    X = pd.DataFrame(
        X,
        columns=X.columns
    )

    return (
        X,
        y,
        feature_encoders,
        target_encoder
    )


# ============================================================
# DATASET SUMMARY
# ============================================================

def dataset_summary(df):

    summary = {

        "rows": df.shape[0],

        "columns": df.shape[1],

        "duplicate_rows":
            df.duplicated().sum(),

        "missing_values":
            df.isnull().sum().sum(),

        "numerical_columns":
            len(
                df.select_dtypes(
                    include=np.number
                ).columns
            ),

        "categorical_columns":
            len(
                df.select_dtypes(
                    exclude=np.number
                ).columns
            )

    }

    return summary


# ============================================================
# NUMERICAL COLUMN NAMES
# ============================================================

def get_numerical_columns(df):

    return list(
        df.select_dtypes(
            include=np.number
        ).columns
    )


# ============================================================
# CATEGORICAL COLUMN NAMES
# ============================================================

def get_categorical_columns(df):

    return list(
        df.select_dtypes(
            exclude=np.number
        ).columns
    )


# ============================================================
# MISSING VALUE REPORT
# ============================================================

def missing_value_report(df):

    report = pd.DataFrame({

        "Column":
            df.columns,

        "Missing Values":
            df.isnull().sum().values,

        "Missing Percentage":
            (
                df.isnull().sum().values
                / len(df)
                * 100
            )

    })

    return report


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print(
        "Preprocessing module loaded successfully."
    )
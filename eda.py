import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# DATASET OVERVIEW
# ============================================================

def show_dataset_overview(df):

    st.subheader("📋 Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Rows",
            df.shape[0]
        )

    with col2:
        st.metric(
            "Total Columns",
            df.shape[1]
        )

    with col3:
        st.metric(
            "Missing Values",
            int(df.isnull().sum().sum())
        )

    with col4:
        st.metric(
            "Duplicate Rows",
            int(df.duplicated().sum())
        )

    st.write("### Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )


# ============================================================
# DATA TYPES
# ============================================================

def show_data_types(df):

    st.subheader("🔤 Data Types")

    datatype_df = pd.DataFrame({

        "Column": df.columns,

        "Data Type": [
            str(dtype)
            for dtype in df.dtypes
        ],

        "Unique Values": [
            df[column].nunique()
            for column in df.columns
        ]

    })

    st.dataframe(
        datatype_df,
        use_container_width=True
    )


# ============================================================
# MISSING VALUE ANALYSIS
# ============================================================

def show_missing_values(df):

    st.subheader("⚠️ Missing Value Analysis")

    missing = df.isnull().sum()

    missing = missing[
        missing > 0
    ]

    if missing.empty:

        st.success(
            "✅ No missing values found in the dataset."
        )

    else:

        missing_df = pd.DataFrame({

            "Column": missing.index,

            "Missing Values": missing.values,

            "Percentage": (
                missing.values
                / len(df)
                * 100
            ).round(2)

        })

        st.dataframe(
            missing_df,
            use_container_width=True
        )


# ============================================================
# DESCRIPTIVE STATISTICS
# ============================================================

def show_statistics(df):

    st.subheader("📊 Descriptive Statistics")

    numerical_df = df.select_dtypes(
        include=np.number
    )

    if numerical_df.empty:

        st.info(
            "No numerical columns available."
        )

    else:

        st.dataframe(
            numerical_df.describe().round(2),
            use_container_width=True
        )


# ============================================================
# NUMERICAL DISTRIBUTION
# ============================================================

def show_numerical_distribution(df):

    st.subheader("📈 Numerical Feature Distribution")

    numerical_columns = list(
        df.select_dtypes(
            include=np.number
        ).columns
    )

    if not numerical_columns:

        st.info(
            "No numerical columns found."
        )

        return

    selected_column = st.selectbox(
        "Select numerical column",
        numerical_columns
    )

    fig, ax = plt.subplots(
        figsize=(8, 4)
    )

    sns.histplot(
        df[selected_column].dropna(),
        kde=True,
        ax=ax
    )

    ax.set_title(
        f"Distribution of {selected_column}"
    )

    ax.set_xlabel(
        selected_column
    )

    ax.set_ylabel(
        "Frequency"
    )

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# BOX PLOT
# ============================================================

def show_boxplot(df):

    st.subheader("📦 Box Plot")

    numerical_columns = list(
        df.select_dtypes(
            include=np.number
        ).columns
    )

    if not numerical_columns:

        st.info(
            "No numerical columns found."
        )

        return

    selected_column = st.selectbox(
        "Select column for Box Plot",
        numerical_columns,
        key="boxplot_column"
    )

    fig, ax = plt.subplots(
        figsize=(8, 4)
    )

    sns.boxplot(
        x=df[selected_column],
        ax=ax
    )

    ax.set_title(
        f"Box Plot of {selected_column}"
    )

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# CATEGORICAL DISTRIBUTION
# ============================================================

def show_categorical_distribution(df):

    st.subheader("📊 Categorical Feature Distribution")

    categorical_columns = list(
        df.select_dtypes(
            exclude=np.number
        ).columns
    )

    if not categorical_columns:

        st.info(
            "No categorical columns found."
        )

        return

    selected_column = st.selectbox(
        "Select categorical column",
        categorical_columns,
        key="categorical_column"
    )

    value_counts = (
        df[selected_column]
        .value_counts()
        .head(20)
    )

    fig, ax = plt.subplots(
        figsize=(9, 5)
    )

    value_counts.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title(
        f"Distribution of {selected_column}"
    )

    ax.set_xlabel(
        selected_column
    )

    ax.set_ylabel(
        "Count"
    )

    plt.xticks(
        rotation=45,
        ha="right"
    )

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# CORRELATION HEATMAP
# ============================================================

def show_correlation(df):

    st.subheader("🔥 Correlation Heatmap")

    numerical_df = df.select_dtypes(
        include=np.number
    )

    if numerical_df.shape[1] < 2:

        st.info(
            "At least two numerical columns "
            "are required for correlation analysis."
        )

        return

    correlation = numerical_df.corr()

    fig, ax = plt.subplots(
        figsize=(10, 7)
    )

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        ax=ax
    )

    ax.set_title(
        "Feature Correlation Heatmap"
    )

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# OUTLIER ANALYSIS
# ============================================================

def show_outlier_analysis(df):

    st.subheader("🚨 Outlier Analysis")

    numerical_columns = list(
        df.select_dtypes(
            include=np.number
        ).columns
    )

    if not numerical_columns:

        st.info(
            "No numerical columns found."
        )

        return

    selected_column = st.selectbox(
        "Select column",
        numerical_columns,
        key="outlier_column"
    )

    values = df[
        selected_column
    ].dropna()

    Q1 = values.quantile(0.25)

    Q3 = values.quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR

    upper_limit = Q3 + 1.5 * IQR

    outliers = values[
        (values < lower_limit)
        |
        (values > upper_limit)
    ]

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Q1",
            round(Q1, 2)
        )

    with col2:

        st.metric(
            "Q3",
            round(Q3, 2)
        )

    with col3:

        st.metric(
            "Outliers",
            len(outliers)
        )

    st.write(
        f"Lower Limit: **{lower_limit:.2f}**"
    )

    st.write(
        f"Upper Limit: **{upper_limit:.2f}**"
    )


# ============================================================
# TARGET DISTRIBUTION
# ============================================================

def show_target_distribution(df):

    st.subheader("🎯 Target Distribution")

    possible_targets = [

        "target",
        "Target",
        "credit_risk",
        "Credit_Risk",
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

    target_column = None

    for column in possible_targets:

        if column in df.columns:

            target_column = column

            break

    if target_column is None:

        st.info(
            "Target column could not be automatically identified."
        )

        return

    st.write(
        f"Target Column: **{target_column}**"
    )

    target_counts = (
        df[target_column]
        .value_counts()
    )

    col1, col2 = st.columns(2)

    with col1:

        st.dataframe(
            target_counts,
            use_container_width=True
        )

    with col2:

        fig, ax = plt.subplots(
            figsize=(6, 4)
        )

        target_counts.plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(
            "Credit Approval / Risk Distribution"
        )

        ax.set_xlabel(
            target_column
        )

        ax.set_ylabel(
            "Count"
        )

        plt.xticks(
            rotation=45,
            ha="right"
        )

        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)


# ============================================================
# COMPLETE EDA FUNCTION
# ============================================================

def show_eda(df):

    st.header(
        "📊 Exploratory Data Analysis"
    )

    st.write(
        "EDA helps us understand the credit dataset "
        "before applying machine learning."
    )

    st.divider()

    # Dataset overview
    show_dataset_overview(df)

    st.divider()

    # Data types
    show_data_types(df)

    st.divider()

    # Missing values
    show_missing_values(df)

    st.divider()

    # Statistics
    show_statistics(df)

    st.divider()

    # Target distribution
    show_target_distribution(df)

    st.divider()

    # Numerical distribution
    show_numerical_distribution(df)

    st.divider()

    # Box plot
    show_boxplot(df)

    st.divider()

    # Categorical distribution
    show_categorical_distribution(df)

    st.divider()

    # Correlation
    show_correlation(df)

    st.divider()

    # Outlier analysis
    show_outlier_analysis(df)
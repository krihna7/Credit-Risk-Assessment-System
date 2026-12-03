import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


DATA_PATH = "data/loan_data.csv"


def show_eda_page():
    st.title("📊 Exploratory Data Analysis")
    st.markdown("Understanding the loan dataset used to train the model.")
    st.divider()

    try:
        df = pd.read_csv(DATA_PATH)
        df = df.drop(columns=["Loan_ID"], errors="ignore")
    except Exception as e:
        st.error(f"Could not load dataset: {e}")
        return

    # ── Overview ──────────────────────────────────────────
    st.subheader("📋 Dataset Overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Rows", df.shape[0])
    c2.metric("Columns", df.shape[1])
    c3.metric("Missing Values", int(df.isnull().sum().sum()))
    c4.metric("Duplicate Rows", int(df.duplicated().sum()))

    with st.expander("View Raw Data (first 20 rows)"):
        st.dataframe(df.head(20), use_container_width=True)

    st.divider()

    # ── Target Distribution ───────────────────────────────
    st.subheader("🎯 Target Distribution — Loan Status")
    col1, col2 = st.columns(2)

    target_counts = df["Loan_Status"].value_counts()
    labels = ["Approved (Y)", "Rejected (N)"]
    sizes = [target_counts.get("Y", 0), target_counts.get("N", 0)]

    with col1:
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.pie(sizes, labels=labels, autopct="%1.1f%%",
               colors=["#2ecc71", "#e74c3c"], startangle=90)
        ax.set_title("Loan Approval Distribution")
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.bar(["Approved", "Rejected"], sizes, color=["#2ecc71", "#e74c3c"])
        ax.set_ylabel("Count")
        ax.set_title("Loan Status Count")
        for i, v in enumerate(sizes):
            ax.text(i, v + 5, str(v), ha="center", fontweight="bold")
        st.pyplot(fig)
        plt.close(fig)

    st.divider()

    # ── Numerical Distribution ────────────────────────────
    st.subheader("📈 Numerical Feature Distributions")
    num_cols = list(df.select_dtypes(include=np.number).columns)

    fig, axes = plt.subplots(2, 3, figsize=(14, 7))
    axes = axes.flatten()
    for i, col in enumerate(num_cols[:6]):
        sns.histplot(df[col].dropna(), kde=True, ax=axes[i], color="#3498db")
        axes[i].set_title(f"Distribution of {col}")
        axes[i].set_xlabel(col)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    # ── Categorical Distributions ─────────────────────────
    st.subheader("📊 Categorical Feature Distributions")
    cat_cols = list(df.select_dtypes(exclude=np.number).columns)
    cat_cols = [c for c in cat_cols if c != "Loan_Status"]

    cols_per_row = 3
    for i in range(0, len(cat_cols), cols_per_row):
        row_cols = st.columns(cols_per_row)
        for j, col in enumerate(cat_cols[i:i+cols_per_row]):
            with row_cols[j]:
                fig, ax = plt.subplots(figsize=(4, 3))
                vc = df[col].value_counts()
                ax.bar(vc.index, vc.values, color="#9b59b6")
                ax.set_title(col)
                plt.xticks(rotation=30, ha="right", fontsize=8)
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)

    st.divider()

    # ── Correlation Heatmap ───────────────────────────────
    st.subheader("🔥 Correlation Heatmap")
    num_df = df.select_dtypes(include=np.number)
    if num_df.shape[1] >= 2:
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.heatmap(num_df.corr(), annot=True, fmt=".2f",
                    cmap="coolwarm", ax=ax, linewidths=0.5)
        ax.set_title("Numerical Feature Correlation")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    st.divider()

    # ── Missing Values ────────────────────────────────────
    st.subheader("⚠️ Missing Value Analysis")
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if missing.empty:
        st.success("✅ No missing values found.")
    else:
        missing_df = pd.DataFrame({
            "Column": missing.index,
            "Missing": missing.values,
            "Percentage (%)": (missing.values / len(df) * 100).round(2)
        })
        st.dataframe(missing_df, use_container_width=True)

    st.divider()

    # ── Income vs Loan Amount ─────────────────────────────
    st.subheader("💰 Income vs Loan Amount by Approval")
    fig, ax = plt.subplots(figsize=(9, 5))
    for status, color, label in [("Y", "#2ecc71", "Approved"), ("N", "#e74c3c", "Rejected")]:
        subset = df[df["Loan_Status"] == status]
        ax.scatter(subset["ApplicantIncome"], subset["LoanAmount"],
                   alpha=0.5, color=color, label=label, s=30)
    ax.set_xlabel("Applicant Income")
    ax.set_ylabel("Loan Amount")
    ax.set_title("Income vs Loan Amount")
    ax.legend()
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    # ── Descriptive Stats ─────────────────────────────────
    st.divider()
    st.subheader("📐 Descriptive Statistics")
    st.dataframe(df.describe().round(2), use_container_width=True)

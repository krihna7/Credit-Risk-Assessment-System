import streamlit as st
import pandas as pd
import numpy as np
from database import save_prediction
from datetime import datetime


def show_bulk_predict(model_package, user_id: int = None):
    st.title("📊 Bulk Prediction")
    st.markdown("Upload a CSV file to predict multiple loan applications at once")
    st.divider()
    
    if model_package is None:
        st.error("Model not loaded. Please run `python train_model.py` first.")
        return
    
    model = model_package["model"]
    target_encoder = model_package["target_encoder"]
    feature_columns = model_package["feature_columns"]
    
    # Expected columns
    st.subheader("📋 CSV File Requirements")
    st.write("Your CSV file must contain the following columns (in any order):")
    
    expected_cols = {
        "Gender": "Male, Female",
        "Married": "Yes, No",
        "Dependents": "0, 1, 2, 3+",
        "Education": "Graduate, Not Graduate",
        "Self_Employed": "Yes, No",
        "ApplicantIncome": "Numeric (e.g., 5000)",
        "CoapplicantIncome": "Numeric (e.g., 2000)",
        "LoanAmount": "Numeric in thousands (e.g., 150)",
        "Loan_Amount_Term": "Numeric in months (e.g., 360)",
        "Credit_History": "1.0 (Good) or 0.0 (Bad)",
        "Property_Area": "Urban, Semiurban, Rural"
    }
    
    cols_df = pd.DataFrame(list(expected_cols.items()), columns=["Column Name", "Expected Values"])
    st.dataframe(cols_df, use_container_width=True)
    
    st.divider()
    
    # Sample CSV download
    st.subheader("📥 Download Sample Template")
    sample_data = pd.DataFrame([
        {
            "Gender": "Male",
            "Married": "Yes",
            "Dependents": "2",
            "Education": "Graduate",
            "Self_Employed": "No",
            "ApplicantIncome": 5000,
            "CoapplicantIncome": 2000,
            "LoanAmount": 150,
            "Loan_Amount_Term": 360,
            "Credit_History": 1.0,
            "Property_Area": "Urban"
        },
        {
            "Gender": "Female",
            "Married": "No",
            "Dependents": "0",
            "Education": "Graduate",
            "Self_Employed": "Yes",
            "ApplicantIncome": 4500,
            "CoapplicantIncome": 0,
            "LoanAmount": 100,
            "Loan_Amount_Term": 180,
            "Credit_History": 1.0,
            "Property_Area": "Semiurban"
        }
    ])
    
    sample_csv = sample_data.to_csv(index=False)
    st.download_button(
        "⬇️ Download Sample CSV",
        data=sample_csv,
        file_name="loan_prediction_template.csv",
        mime="text/csv"
    )
    
    st.divider()
    
    # File upload
    st.subheader("📤 Upload Your CSV File")
    uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'])
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            
            st.success(f"✅ File uploaded successfully! Found {len(df)} rows.")
            
            # Validate columns
            missing_cols = set(feature_columns) - set(df.columns)
            if missing_cols:
                st.error(f"❌ Missing required columns: {', '.join(missing_cols)}")
                return
            
            # Show preview
            with st.expander("👀 Preview Uploaded Data"):
                st.dataframe(df.head(10), use_container_width=True)
            
            # Predict button
            if st.button("🚀 Run Bulk Prediction", type="primary", use_container_width=True):
                with st.spinner("Processing predictions..."):
                    # Prepare data
                    input_data = df[feature_columns].copy()
                    
                    # Make predictions
                    probas = model.predict_proba(input_data)
                    preds_encoded = model.predict(input_data)
                    preds_labels = target_encoder.inverse_transform(preds_encoded)
                    
                    # Get approval probabilities
                    classes = list(target_encoder.classes_)
                    approved_idx = classes.index("Y") if "Y" in classes else 1
                    approval_probs = probas[:, approved_idx]
                    
                    # Calculate risk scores
                    risk_scores = (1 - approval_probs) * 100
                    
                    # Add results to dataframe
                    df['Prediction'] = ['Approved' if p == 'Y' else 'Rejected' for p in preds_labels]
                    df['Approval_Probability'] = approval_probs
                    df['Risk_Score'] = risk_scores
                    
                    # Save to database if user is logged in
                    if user_id:
                        for idx, row in df.iterrows():
                            save_prediction({
                                "user_id": user_id,
                                "gender": row["Gender"],
                                "married": row["Married"],
                                "dependents": str(row["Dependents"]),
                                "education": row["Education"],
                                "self_employed": row["Self_Employed"],
                                "applicant_income": float(row["ApplicantIncome"]),
                                "coapplicant_income": float(row["CoapplicantIncome"]),
                                "loan_amount": float(row["LoanAmount"]),
                                "loan_term": float(row["Loan_Amount_Term"]),
                                "credit_history": float(row["Credit_History"]),
                                "property_area": row["Property_Area"],
                                "prediction": row["Prediction"],
                                "probability": float(row["Approval_Probability"]),
                                "risk_score": float(row["Risk_Score"])
                            })
                        st.success(f"✅ {len(df)} predictions saved to database!")
                
                st.divider()
                
                # Display results
                st.subheader("📊 Prediction Results")
                
                # Summary metrics
                col1, col2, col3, col4 = st.columns(4)
                total = len(df)
                approved = len(df[df['Prediction'] == 'Approved'])
                rejected = len(df[df['Prediction'] == 'Rejected'])
                approval_rate = (approved / total * 100) if total > 0 else 0
                
                col1.metric("Total Applications", total)
                col2.metric("✅ Approved", approved)
                col3.metric("❌ Rejected", rejected)
                col4.metric("Approval Rate", f"{approval_rate:.1f}%")
                
                st.divider()
                
                # Results table
                st.subheader("📋 Detailed Results")
                
                # Format display
                display_df = df.copy()
                display_df['Approval_Probability'] = display_df['Approval_Probability'].apply(lambda x: f"{x*100:.1f}%")
                display_df['Risk_Score'] = display_df['Risk_Score'].apply(lambda x: f"{x:.1f}")
                
                # Color coding
                def color_prediction(val):
                    if val == "Approved":
                        return "background-color: #d4edda; color: #155724; font-weight: bold"
                    elif val == "Rejected":
                        return "background-color: #f8d7da; color: #721c24; font-weight: bold"
                    return ""
                
                styled_df = display_df.style.applymap(color_prediction, subset=['Prediction'])
                st.dataframe(styled_df, use_container_width=True, height=400)
                
                # Download results
                st.divider()
                results_csv = df.to_csv(index=False)
                st.download_button(
                    "📥 Download Results as CSV",
                    data=results_csv,
                    file_name=f"prediction_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    type="primary",
                    use_container_width=True
                )
                
        except Exception as e:
            st.error(f"❌ Error processing file: {str(e)}")
            st.info("Please ensure your CSV file matches the required format.")

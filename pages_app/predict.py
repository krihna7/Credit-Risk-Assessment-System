import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import shap
from database import save_prediction


def show_predict(model_package, user_id: int = None):
    # Custom CSS for attractive UI
    st.markdown("""
    <style>
    .stForm {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    .prediction-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        color: white;
    }
    .success-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    h1 {
        background: linear-gradient(90deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem !important;
        font-weight: 800 !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.title("🔍 AI-Powered Loan Approval Prediction")
    st.markdown("### 🎯 Get instant loan decision with detailed AI analysis")
    st.divider()

    if model_package is None:
        st.error("⚠️ Model not loaded. Please run `python train_model.py` first.")
        return

    model = model_package["model"]
    target_encoder = model_package["target_encoder"]
    feature_columns = model_package["feature_columns"]

    # ── Input Form ────────────────────────────────────────
    with st.form("prediction_form"):
        st.markdown("### 👤 Personal Information")
        st.markdown("*Please provide accurate personal details for loan assessment*")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("#### 👥 Gender")
            gender = st.radio(
                "Select Gender",
                ["Male", "Female"],
                help="Select applicant's gender",
                horizontal=True,
                label_visibility="collapsed"
            )
            st.markdown(f"**Selected:** {gender}")
            
            st.markdown("---")
            married = st.selectbox("💑 Marital Status", ["Yes", "No"], help="Are you married?")
            
        with col2:
            dependents = st.selectbox("👨‍👩‍👧‍👦 Number of Dependents", ["0", "1", "2", "3+"], 
                                     help="Number of people dependent on you financially")
            st.caption("Select total number of dependents (children, parents, etc.)")
            
        with col3:
            self_employed = st.selectbox("💼 Employment Status", ["No", "Yes"], 
                                        help="Are you self-employed or salaried?")
            if self_employed == "Yes":
                st.info("💡 Self-employed applicants may need additional documentation")
            else:
                st.success("✅ Salaried employment")

        st.markdown("---")
        st.markdown("### 🎓 Education Information")
        st.markdown("*Provide complete educational background details*")
        
        col_edu1, col_edu2 = st.columns(2)
        
        with col_edu1:
            # First ask: Are you educated?
            st.markdown("#### 📚 Educational Status")
            is_educated = st.radio(
                "Are you formally educated?",
                ["Graduate", "Not Graduate"],
                help="Graduate means you have completed Bachelor's degree or higher",
                horizontal=False
            )
            
            if is_educated == "Graduate":
                st.success("✅ Graduate - Completed degree education")
            else:
                st.warning("📌 Not Graduate - No degree or below graduation level")
        
        with col_edu2:
            # Then ask: What specific degree?
            st.markdown("#### 🎯 Degree/Qualification Details")
            
            if is_educated == "Graduate":
                st.markdown("**Select your completed degree:**")
                education_detailed = st.selectbox(
                    "Degree Completed",
                    [
                        # Bachelor's Degrees - Engineering
                        "B.E. / B.Tech - Computer Science",
                        "B.E. / B.Tech - Mechanical Engineering",
                        "B.E. / B.Tech - Electrical Engineering",
                        "B.E. / B.Tech - Civil Engineering",
                        "B.E. / B.Tech - Electronics & Communication",
                        "B.E. / B.Tech - Information Technology",
                        "B.E. / B.Tech - Chemical Engineering",
                        "B.E. / B.Tech - Automobile Engineering",
                        "B.E. / B.Tech - Other Specialization",
                        
                        # Bachelor's Degrees - Science
                        "B.Sc. - Physics",
                        "B.Sc. - Chemistry",
                        "B.Sc. - Mathematics",
                        "B.Sc. - Biology/Biotechnology",
                        "B.Sc. - Computer Science",
                        "B.Sc. - Information Technology",
                        "B.Sc. - Nursing",
                        "B.Sc. - Agriculture",
                        "B.Sc. - Other",
                        
                        # Bachelor's Degrees - Arts & Humanities
                        "B.A. - English Literature",
                        "B.A. - History",
                        "B.A. - Economics",
                        "B.A. - Political Science",
                        "B.A. - Psychology",
                        "B.A. - Sociology",
                        "B.A. - Geography",
                        "B.A. - Philosophy",
                        "B.A. - Other",
                        
                        # Bachelor's Degrees - Commerce & Business
                        "B.Com. - Accounting & Finance",
                        "B.Com. - Banking & Insurance",
                        "B.Com. - Taxation",
                        "B.Com. - General",
                        "BBA - Business Administration",
                        "BCA - Computer Applications",
                        "B.B.A - International Business",
                        
                        # Other Bachelor's Degrees
                        "B.Arch. - Architecture",
                        "BFA - Fine Arts",
                        "B.Ed. - Education",
                        "LLB - Law (3 Years)",
                        "B.A. LLB - Law (5 Years)",
                        "B.Pharm. - Pharmacy",
                        "BDS - Dental Surgery",
                        "BAMS - Ayurvedic Medicine",
                        "BHMS - Homeopathic Medicine",
                        "BPT - Physiotherapy",
                        "B.Des. - Design",
                        
                        # Master's Degrees - Engineering
                        "M.E. / M.Tech - Computer Science",
                        "M.E. / M.Tech - Mechanical Engineering",
                        "M.E. / M.Tech - Electrical Engineering",
                        "M.E. / M.Tech - Civil Engineering",
                        "M.E. / M.Tech - Electronics & Communication",
                        "M.E. / M.Tech - Information Technology",
                        "M.E. / M.Tech - Other",
                        
                        # Master's Degrees - Science
                        "M.Sc. - Physics",
                        "M.Sc. - Chemistry",
                        "M.Sc. - Mathematics",
                        "M.Sc. - Computer Science",
                        "M.Sc. - Biotechnology",
                        "M.Sc. - Environmental Science",
                        "M.Sc. - Data Science",
                        "M.Sc. - Other",
                        
                        # Master's Degrees - Arts
                        "M.A. - English",
                        "M.A. - Economics",
                        "M.A. - Political Science",
                        "M.A. - Psychology",
                        "M.A. - Sociology",
                        "M.A. - History",
                        "M.A. - Other",
                        
                        # Master's Degrees - Business & Management
                        "MBA - Finance",
                        "MBA - Marketing",
                        "MBA - Human Resources",
                        "MBA - Operations Management",
                        "MBA - International Business",
                        "MBA - Information Technology",
                        "MBA - General Management",
                        "M.Com. - Accounting",
                        "M.Com. - Finance",
                        "M.Com. - Banking",
                        "MCA - Master of Computer Applications",
                        
                        # Professional Master's Degrees
                        "M.Arch. - Architecture",
                        "MFA - Fine Arts",
                        "M.Ed. - Education",
                        "LLM - Law",
                        "M.Pharm. - Pharmacy",
                        "MPH - Public Health",
                        "MSW - Social Work",
                        "MDS - Dental Surgery",
                        
                        # Doctoral & Professional Degrees
                        "Ph.D. - Engineering",
                        "Ph.D. - Science",
                        "Ph.D. - Arts & Humanities",
                        "Ph.D. - Management",
                        "Ph.D. - Commerce",
                        "Ph.D. - Other",
                        "MBBS - Medical Doctor",
                        "MD - Doctor of Medicine",
                        "MS - Master of Surgery",
                        
                        # Professional Certifications
                        "CA - Chartered Accountant",
                        "CS - Company Secretary",
                        "CMA - Cost & Management Accountant",
                        "CFA - Chartered Financial Analyst",
                        "CPA - Certified Public Accountant",
                        "FRM - Financial Risk Manager",
                        "PMP - Project Management Professional",
                        
                        # Other
                        "Other Graduate Degree"
                    ],
                    help="Select your highest completed degree"
                )
                education = "Graduate"
                
            else:  # Not Graduate
                st.markdown("**Select your education level:**")
                education_detailed = st.selectbox(
                    "Highest Qualification",
                    [
                        "No Formal Education",
                        "Primary School (1st-5th)",
                        "Middle School (6th-8th)",
                        "10th Grade / SSC / Matriculation",
                        "12th Grade / HSC / Intermediate / Senior Secondary",
                        "ITI - Industrial Training Institute",
                        "Polytechnic Diploma (3 Years)",
                        "Diploma - Engineering",
                        "Diploma - Computer Science",
                        "Diploma - Business/Commerce",
                        "Diploma - Hotel Management",
                        "Diploma - Other",
                        "Certificate Course",
                        "Vocational Training",
                        "Other Non-Graduate Qualification"
                    ],
                    help="Select your highest education level"
                )
                education = "Not Graduate"
        
        # Display education summary
        st.markdown("---")
        col_summary1, col_summary2 = st.columns(2)
        with col_summary1:
            st.info(f"**Educational Status:** {education}")
        with col_summary2:
            st.info(f"**Qualification:** {education_detailed}")

        st.markdown("---")
            
        with col3:
         st.markdown("---")
        st.markdown("### 🏠 Property Information")
        st.markdown("*Details about the property for which loan is required*")
        
        property_type = st.selectbox(
            "🏠 Property Area & Type",
            [
                "Urban",
                "Semiurban", 
                "Rural"
            ],
            help="Select the area where your property is located"
        )
        
        # Map to property_area for model
        property_area = property_type
        
        # Show appropriate property details based on selection
        if property_area == "Urban":
            st.info("🏙️ **Urban Area:** Metropolitan cities, developed infrastructure, high property value")
        elif property_area == "Semiurban":
            st.info("🏘️ **Semiurban Area:** Tier-2/3 cities, developing infrastructure, moderate property value")
        else:
            st.info("🌾 **Rural Area:** Villages, agricultural areas, lower property value")

        st.markdown("---")
        st.markdown("### 💳 Loan Type & Documentation")
        st.markdown("*Select loan type and view required documents*")
        
        # Loan Type Selection with Documentation
        loan_type = st.selectbox(
            "🏦 Type of Loan",
            [
                "Home Loan",
                "Education Loan",
                "Personal Loan",
                "Car Loan",
                "Business Loan",
                "Gold Loan",
                "Agricultural Loan",
                "Property Loan",
                "Medical Loan",
                "Travel Loan",
                "Debt Consolidation Loan",
                "Marriage Loan",
                "Two-Wheeler Loan",
                "Working Capital Loan",
                "Other"
            ],
            help="Select the type of loan you're applying for"
        )
        
        # Display required documents based on loan type
        st.markdown("#### 📄 Required Documentation")
        
        loan_docs = {
            "Home Loan": [
                "✅ Property documents (Sale deed, Title deed, Registry)",
                "✅ Property valuation report",
                "✅ NOC from builder/society",
                "✅ Approved building plan",
                "✅ Income proof (Salary slips, ITR)",
                "✅ Bank statements (6 months)",
                "✅ Identity & address proof",
                "✅ Passport size photographs"
            ],
            "Education Loan": [
                "✅ Admission letter from educational institution",
                "✅ Fee structure/proforma invoice",
                "✅ Academic records (10th, 12th, graduation)",
                "✅ Entrance exam scorecard",
                "✅ Co-applicant income proof",
                "✅ Collateral documents (if applicable)",
                "✅ Identity & address proof",
                "✅ Bank statements (6 months)"
            ],
            "Personal Loan": [
                "✅ Income proof (Salary slips - 3 months)",
                "✅ Bank statements (6 months)",
                "✅ Employment proof/offer letter",
                "✅ Identity proof (Aadhar, PAN)",
                "✅ Address proof",
                "✅ Passport size photographs",
                "✅ ITR (last 2 years for self-employed)"
            ],
            "Car Loan": [
                "✅ Proforma invoice from dealer",
                "✅ Insurance quotation",
                "✅ Income proof (Salary slips/ITR)",
                "✅ Bank statements (6 months)",
                "✅ Driving license",
                "✅ Identity & address proof",
                "✅ Employment proof",
                "✅ Passport size photographs"
            ],
            "Business Loan": [
                "✅ Business registration certificate",
                "✅ Business plan & financial projections",
                "✅ ITR (last 3 years)",
                "✅ Bank statements (12 months)",
                "✅ GST registration & returns",
                "✅ Balance sheet & P&L statements",
                "✅ Partnership deed/MOA-AOA",
                "✅ Collateral documents (if applicable)"
            ],
            "Gold Loan": [
                "✅ Gold jewelry (as collateral)",
                "✅ Purchase invoice of gold (if available)",
                "✅ Identity proof",
                "✅ Address proof",
                "✅ Passport size photographs",
                "✅ Bank account details"
            ],
            "Agricultural Loan": [
                "✅ Land ownership documents (7/12, 8A extract)",
                "✅ Survey map & land records",
                "✅ Crop/cultivation details",
                "✅ Income proof from agriculture",
                "✅ Identity & address proof",
                "✅ Bank statements (6 months)",
                "✅ NOC from revenue department"
            ],
            "Property Loan": [
                "✅ Property documents (Title deed, Registry)",
                "✅ Property valuation report",
                "✅ Property tax receipts",
                "✅ Encumbrance certificate",
                "✅ Income proof",
                "✅ Bank statements (6 months)",
                "✅ Identity & address proof"
            ],
            "Medical Loan": [
                "✅ Medical bills/estimates",
                "✅ Doctor's prescription/medical reports",
                "✅ Hospital admission documents",
                "✅ Income proof",
                "✅ Bank statements (3 months)",
                "✅ Identity & address proof",
                "✅ Insurance documents (if any)"
            ],
            "Travel Loan": [
                "✅ Travel itinerary/bookings",
                "✅ Visa documents (if applicable)",
                "✅ Tour package details",
                "✅ Income proof",
                "✅ Bank statements (3 months)",
                "✅ Identity & address proof",
                "✅ Employment proof"
            ],
            "Debt Consolidation Loan": [
                "✅ Existing loan statements",
                "✅ List of current debts",
                "✅ Income proof",
                "✅ Bank statements (6 months)",
                "✅ Credit report",
                "✅ Identity & address proof",
                "✅ Employment proof"
            ],
            "Marriage Loan": [
                "✅ Wedding invitation/booking receipts",
                "✅ Vendor quotations",
                "✅ Income proof",
                "✅ Bank statements (6 months)",
                "✅ Identity & address proof",
                "✅ Employment proof",
                "✅ Co-applicant documents"
            ],
            "Two-Wheeler Loan": [
                "✅ Proforma invoice from dealer",
                "✅ Insurance quotation",
                "✅ Income proof",
                "✅ Bank statements (3 months)",
                "✅ Driving license",
                "✅ Identity & address proof",
                "✅ Passport size photographs"
            ],
            "Working Capital Loan": [
                "✅ Business registration documents",
                "✅ ITR (last 2 years)",
                "✅ Bank statements (12 months)",
                "✅ Balance sheet & P&L statement",
                "✅ GST returns",
                "✅ Stock statements",
                "✅ Debtor/creditor list",
                "✅ Business ownership proof"
            ],
            "Other": [
                "✅ Income proof",
                "✅ Bank statements (6 months)",
                "✅ Identity & address proof",
                "✅ Purpose of loan documents",
                "✅ Collateral documents (if applicable)"
            ]
        }
        
        # Display documents in a nice format
        col_doc1, col_doc2 = st.columns(2)
        docs = loan_docs.get(loan_type, loan_docs["Other"])
        mid_point = len(docs) // 2
        
        with col_doc1:
            for doc in docs[:mid_point]:
                st.caption(doc)
        
        with col_doc2:
            for doc in docs[mid_point:]:
                st.caption(doc)
        
        st.markdown("---")
        st.markdown("### 💰 Financial Information")
        st.markdown("*Income, loan amount, and credit history details*")
        
        col4, col5 = st.columns(2)

        with col4:
            applicant_income = st.number_input(
                "� Applicant Monthly Income (₹)",
                min_value=0,
                value=5000,
                step=100,
                help="Your gross monthly income (Numeric e.g., 5000)"
            )
            st.caption(f"📊 Annual Income: ₹{applicant_income * 12:,.0f}")
            
            coapplicant_income = st.number_input(
                "👥 Co-applicant Monthly Income (₹)",
                min_value=0,
                value=2000,
                step=100,
                help="Co-applicant's gross monthly income (Numeric e.g., 2000)"
            )
            st.caption(f"📊 Combined Monthly: ₹{applicant_income + coapplicant_income:,.0f}")
            
            loan_amount = st.number_input(
                "🏦 Loan Amount (₹ in thousands)",
                min_value=10.0,
                max_value=10000.0,
                value=150.0,
                step=10.0,
                help="Total loan amount in thousands (Numeric e.g., 150 means ₹1,50,000)"
            )
            st.caption(f"� Total Loan: ₹{loan_amount * 1000:,.0f}")

        with col5:
            loan_term = st.selectbox(
                "� Loan Amount Term (months)",
                [12.0, 36.0, 60.0, 84.0, 120.0, 180.0, 240.0, 300.0, 360.0],
                index=8,
                format_func=lambda x: f"{int(x)} months ({int(x)//12} years)" if x >= 12 else f"{int(x)} months",
                help="Loan repayment duration (Numeric e.g., 360)"
            )
            
            st.markdown("#### 📊 Credit History")
            credit_history_display = st.radio(
                "Do you have a good credit history?",
                ["1.0 (Good)", "0.0 (Bad)"],
                help="1.0 = Good credit history, 0.0 = Bad credit history",
                horizontal=True
            )
            
            # Extract numeric value
            credit_history = 1.0 if "1.0" in credit_history_display else 0.0
            
            if credit_history == 1.0:
                st.success("✅ Good Credit History - Better approval chances")
                st.caption("• No payment defaults")
                st.caption("• Regular EMI payments")
                st.caption("• Low credit utilization")
            else:
                st.error("❌ Bad Credit History - May affect approval")
                st.caption("• Past payment defaults")
                st.caption("• Irregular payments")
                st.caption("• High credit utilization")
            
            # Calculate and display EMI
            if loan_amount > 0 and loan_term > 0:
                interest_rate = 0.08  # 8% annual
                monthly_rate = interest_rate / 12
                n_months = loan_term
                emi = (loan_amount * 1000 * monthly_rate * (1 + monthly_rate)**n_months) / \
                      ((1 + monthly_rate)**n_months - 1)
                st.metric("📈 Estimated EMI", f"₹{emi:,.2f}/month")
                
                total_income = applicant_income + coapplicant_income
                if total_income > 0:
                    debt_to_income = (emi / total_income) * 100
                    st.metric("📊 Debt-to-Income Ratio", f"{debt_to_income:.1f}%")
                    if debt_to_income < 40:
                        st.success("✅ Healthy DTI ratio")
                    else:
                        st.warning("⚠️ High DTI ratio")

        st.markdown("---")
        submitted = st.form_submit_button("🚀 Predict Loan Approval", use_container_width=True, type="primary")

    if submitted:
        input_data = pd.DataFrame([{
            "Gender": gender,
            "Married": married,
            "Dependents": dependents,
            "Education": education,
            "Self_Employed": self_employed,
            "ApplicantIncome": applicant_income,
            "CoapplicantIncome": float(coapplicant_income),
            "LoanAmount": loan_amount,
            "Loan_Amount_Term": loan_term,
            "Credit_History": credit_history,
            "Property_Area": property_area
        }])

        input_data = input_data[feature_columns]

        proba = model.predict_proba(input_data)[0]
        pred_encoded = model.predict(input_data)[0]
        pred_label = target_encoder.inverse_transform([pred_encoded])[0]

        # N=Rejected, Y=Approved
        classes = list(target_encoder.classes_)
        approved_idx = classes.index("Y") if "Y" in classes else 1
        approval_prob = proba[approved_idx]
        risk_score = round((1 - approval_prob) * 100, 1)

        st.divider()
        st.markdown("### 🎯 Prediction Results")

        # Enhanced Result Display
        if pred_label == "Y":
            st.markdown("""
            <div style='background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); 
                        padding: 2rem; border-radius: 15px; text-align: center; 
                        box-shadow: 0 10px 30px rgba(0,0,0,0.2);'>
                <h1 style='color: white; font-size: 3rem; margin: 0;'>✅ LOAN APPROVED</h1>
                <p style='color: white; font-size: 1.2rem; margin-top: 1rem;'>
                    Congratulations! Your loan application has been approved.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%); 
                        padding: 2rem; border-radius: 15px; text-align: center; 
                        box-shadow: 0 10px 30px rgba(0,0,0,0.2);'>
                <h1 style='color: white; font-size: 3rem; margin: 0;'>❌ LOAN REJECTED</h1>
                <p style='color: white; font-size: 1.2rem; margin-top: 1rem;'>
                    Unfortunately, your loan application needs improvement.
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        
        res_col1, res_col2, res_col3, res_col4 = st.columns(4)

        with res_col1:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='margin: 0;'>� Gender</h3>
                <h2 style='color: #667eea; margin: 0.5rem 0;'>{gender}</h2>
            </div>
            """, unsafe_allow_html=True)
            
        with res_col2:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='margin: 0;'>🎓 Education</h3>
                <h2 style='color: #667eea; margin: 0.5rem 0;'>{education}</h2>
                <p style='margin: 0; font-size: 0.8rem;'>{education_detailed[:30]}...</p>
            </div>
            """, unsafe_allow_html=True)
            
        with res_col3:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='margin: 0;'>�📊 Approval Rate</h3>
                <h2 style='color: #667eea; margin: 0.5rem 0;'>{approval_prob*100:.1f}%</h2>
            </div>
            """, unsafe_allow_html=True)
            
        with res_col4:
            risk_color = "#2ecc71" if risk_score < 40 else "#f39c12" if risk_score < 70 else "#e74c3c"
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='margin: 0;'>⚠️ Risk Score</h3>
                <h2 style='color: {risk_color}; margin: 0.5rem 0;'>{risk_score}/100</h2>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Detailed Application Summary
        st.markdown("### 📋 Complete Application Details")
        
        col_detail1, col_detail2 = st.columns(2)
        
        with col_detail1:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                        padding: 1.5rem; border-radius: 10px; color: white;'>
                <h4 style='margin: 0 0 1rem 0;'>👤 Personal Information</h4>
            </div>
            """, unsafe_allow_html=True)
            st.info(f"**Gender:** {gender}")
            st.info(f"**Married:** {married}")
            st.info(f"**Dependents:** {dependents}")
            st.info(f"**Education Status:** {education}")
            st.info(f"**Degree/Qualification:** {education_detailed}")
            st.info(f"**Self Employed:** {self_employed}")
        
        with col_detail2:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                        padding: 1.5rem; border-radius: 10px; color: white;'>
                <h4 style='margin: 0 0 1rem 0;'>💰 Financial & Loan Information</h4>
            </div>
            """, unsafe_allow_html=True)
            st.info(f"**Loan Type:** {loan_type}")
            st.info(f"**Applicant Income:** ₹{applicant_income:,.0f} /month")
            st.info(f"**Coapplicant Income:** ₹{coapplicant_income:,.0f} /month")
            st.info(f"**Loan Amount:** ₹{loan_amount:,.0f} thousand")
            st.info(f"**Loan Term:** {int(loan_term)} months")
            st.info(f"**Credit History:** {credit_history} ({'Good' if credit_history == 1.0 else 'Bad'})")
            st.info(f"**Property Area:** {property_area}")

        # ── SHAP Explanation ──────────────────────────────
        st.divider()
        st.markdown("### 🧠 AI Explainability - Why This Decision?")
        st.markdown("*Understanding the key factors that influenced this prediction*")

        try:
            preprocessor = model.named_steps["preprocessor"]
            classifier = model.named_steps["classifier"]
            X_transformed = preprocessor.transform(input_data)

            explainer = shap.TreeExplainer(classifier)
            shap_values = explainer.shap_values(X_transformed)

            # Get feature names after preprocessing
            num_cols = model_package["numerical_cols"]
            cat_pipeline = preprocessor.named_transformers_["cat"]
            ohe = cat_pipeline.named_steps["encoder"]
            cat_feature_names = list(ohe.get_feature_names_out(model_package["categorical_cols"]))
            all_feature_names = num_cols + cat_feature_names

            # Use approved class shap values
            if isinstance(shap_values, list):
                sv = shap_values[approved_idx][0]
            else:
                sv = shap_values[0] if shap_values.ndim == 2 else shap_values[0, :, approved_idx]

            shap_df = pd.DataFrame({
                "Feature": all_feature_names,
                "SHAP Value": sv
            }).sort_values("SHAP Value", key=abs, ascending=False).head(10)

            col_shap1, col_shap2 = st.columns([2, 1])
            
            with col_shap1:
                fig, ax = plt.subplots(figsize=(10, 6))
                colors = ["#2ecc71" if v > 0 else "#e74c3c" for v in shap_df["SHAP Value"]]
                bars = ax.barh(shap_df["Feature"], shap_df["SHAP Value"], color=colors, alpha=0.8, edgecolor='white', linewidth=2)
                ax.axvline(0, color="black", linewidth=1.5, linestyle='-')
                ax.set_xlabel("SHAP Value (Impact on Approval)", fontsize=12, fontweight='bold')
                ax.set_title("Top 10 Feature Contributions to Prediction", fontsize=14, fontweight='bold', pad=20)
                ax.invert_yaxis()
                ax.grid(axis='x', alpha=0.3, linestyle='--')
                
                for bar, val in zip(bars, shap_df["SHAP Value"]):
                    ax.text(val + (0.002 if val >= 0 else -0.002),
                            bar.get_y() + bar.get_height() / 2,
                            f"{val:.3f}", va="center",
                            ha="left" if val >= 0 else "right", fontsize=9, fontweight='bold')
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            
            with col_shap2:
                st.markdown("#### 📊 Feature Impact Legend")
                st.markdown("""
                **🟢 Positive Impact (Green)**  
                Features pushing toward approval
                
                **🔴 Negative Impact (Red)**  
                Features pushing toward rejection
                
                **Key Insights:**
                - Longer bars = Stronger influence
                - Credit history is usually most important
                - Income & loan amount ratio matters
                """)

            st.caption("💡 **SHAP (SHapley Additive exPlanations)** provides transparent AI decision-making by showing how each feature contributed to the prediction.")

            with st.expander("📄 View Detailed SHAP Values Table"):
                st.dataframe(shap_df.reset_index(drop=True), use_container_width=True)

        except Exception as e:
            st.warning(f"⚠️ SHAP explanation unavailable: {e}")

        # ── Additional Insights ────────────────────────────
        st.divider()
        st.markdown("### 💡 Personalized Recommendations")
        
        col_rec1, col_rec2 = st.columns(2)
        
        with col_rec1:
            st.markdown("#### ✅ Application Strengths")
            strengths = []
            if credit_history == 1.0:
                strengths.append("🌟 Good credit history")
            if applicant_income + coapplicant_income > 60000:
                strengths.append("💰 Strong combined income")
            if education == "Graduate":
                strengths.append("🎓 Graduate education")
            if married == "Yes":
                strengths.append("👨‍👩‍👧 Stable marital status")
            if self_employed == "No":
                strengths.append("💼 Salaried employment")
            if coapplicant_income > 0:
                strengths.append("👥 Co-applicant income support")
                
            if strengths:
                for strength in strengths:
                    st.success(strength)
            else:
                st.info("Build your financial profile for better approval chances")
        
        with col_rec2:
            st.markdown("#### ⚠️ Areas to Consider")
            improvements = []
            if credit_history == 0.0:
                improvements.append("📈 Improve credit history - pay dues on time")
            
            total_income = applicant_income + coapplicant_income
            if total_income > 0:
                emi_calculated = (loan_amount * 1000 * 0.08/12 * (1 + 0.08/12)**loan_term) / ((1 + 0.08/12)**loan_term - 1)
                debt_ratio = (emi_calculated / total_income) * 100
                if debt_ratio > 40:
                    improvements.append("📊 Reduce debt-to-income ratio below 40%")
            
            if loan_amount > (total_income * 0.5):
                improvements.append("💵 Consider lower loan amount relative to income")
            if coapplicant_income == 0:
                improvements.append("👥 Add co-applicant for better chances")
            if education == "Not Graduate":
                improvements.append("🎓 Higher education may improve eligibility")
                
            if improvements:
                for improvement in improvements:
                    st.warning(improvement)
            else:
                st.success("Excellent application profile! 🎉")

        # ── Save to DB ────────────────────────────────────
        save_prediction({
            "user_id": user_id,
            "gender": gender, 
            "married": married, 
            "dependents": dependents,
            "education": education_detailed,  # Save detailed education info
            "self_employed": self_employed,
            "applicant_income": applicant_income, 
            "coapplicant_income": coapplicant_income,
            "loan_amount": loan_amount, 
            "loan_term": loan_term,
            "credit_history": credit_history,  # Save as 1.0 or 0.0
            "property_area": property_area,  # Save as Urban/Semiurban/Rural
            "loan_type": loan_type,  # Save loan type
            "prediction": "Approved" if pred_label == "Y" else "Rejected",
            "probability": round(float(approval_prob), 4),
            "risk_score": risk_score
        })

        st.success("✅ Prediction saved to your history with complete details.")
        
        # Show loan type summary
        st.info(f"**Loan Type:** {loan_type}")
        
        # Show expected values reference
        with st.expander("📚 View Expected Data Format & Loan Details"):
            st.markdown(f"""
            ### Loan Application Summary:
            
            **Type of Loan:** {loan_type}
            
            **Required Documents for {loan_type}:**
            """)
            for doc in loan_docs.get(loan_type, loan_docs["Other"]):
                st.markdown(doc)
            
            st.markdown("""
            
            ---
            
            ### Expected Column Values:
            
            | Column Name | Expected Values |
            |-------------|----------------|
            | **Gender** | Male, Female |
            | **Married** | Yes, No |
            | **Dependents** | 0, 1, 2, 3+ |
            | **Education** | Graduate, Not Graduate |
            | **Self_Employed** | Yes, No |
            | **ApplicantIncome** | Numeric (e.g., 5000) |
            | **CoapplicantIncome** | Numeric (e.g., 2000) |
            | **LoanAmount** | Numeric in thousands (e.g., 150) |
            | **Loan_Amount_Term** | Numeric in months (e.g., 360) |
            | **Credit_History** | 1.0 (Good) or 0.0 (Bad) |
            | **Property_Area** | Urban, Semiurban, Rural |
            | **Loan_Type** | Home, Education, Personal, Car, etc. |
            
            ✅ All values in this application match the expected format.
            """)


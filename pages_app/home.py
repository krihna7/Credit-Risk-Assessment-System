import streamlit as st
from database import get_stats


def show_home(model_package):
    # Modern CSS styling
    st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        box-shadow: 0 15px 35px rgba(0,0,0,0.2);
        margin-bottom: 2rem;
    }
    .feature-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        height: 100%;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        transition: transform 0.3s ease;
    }
    .feature-card:hover {
        transform: translateY(-5px);
    }
    .stat-card {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 6px 20px rgba(0,0,0,0.1);
    }
    .model-info {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    }
    h1 {
        font-size: 3rem !important;
        font-weight: 900 !important;
        margin: 0 !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Hero Section
    st.markdown("""
    <div class='main-header'>
        <h1>🏦 AI-Powered Credit Risk Assessment</h1>
        <h3 style='margin-top: 1rem; font-weight: 400;'>
            Predict loan approvals with transparent AI explanations
        </h3>
        <p style='margin-top: 1rem; font-size: 1.1rem; opacity: 0.95;'>
            Powered by Machine Learning | SHAP Explanations | Real-time Analytics
        </p>
    </div>
    """, unsafe_allow_html=True)

    import streamlit as _st
    user = _st.session_state.get("user", {})
    user_id = user.get("id") if not user.get("is_admin") else None

    stats = get_stats(user_id=user_id)

    # Statistics Dashboard
    st.markdown("### 📊 Quick Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    col1.markdown(f"""
    <div class='stat-card' style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;'>
        <h2 style='margin: 0;'>{stats["total"]}</h2>
        <p style='margin: 0.5rem 0 0 0;'>Total Predictions</p>
    </div>
    """, unsafe_allow_html=True)
    
    col2.markdown(f"""
    <div class='stat-card' style='background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); color: white;'>
        <h2 style='margin: 0;'>{stats["approved"]}</h2>
        <p style='margin: 0.5rem 0 0 0;'>✅ Approved</p>
    </div>
    """, unsafe_allow_html=True)
    
    col3.markdown(f"""
    <div class='stat-card' style='background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%); color: white;'>
        <h2 style='margin: 0;'>{stats["rejected"]}</h2>
        <p style='margin: 0.5rem 0 0 0;'>❌ Rejected</p>
    </div>
    """, unsafe_allow_html=True)
    
    col4.markdown(f"""
    <div class='stat-card' style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); color: white;'>
        <h2 style='margin: 0;'>{stats['avg_prob']}%</h2>
        <p style='margin: 0.5rem 0 0 0;'>Avg Approval Rate</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.divider()

    # Features Section
    st.markdown("### 🚀 Key Features")
    
    col_a, col_b, col_c = st.columns(3)

    with col_a:
        st.markdown("""
        <div class='feature-card' style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);'>
            <h1 style='font-size: 3rem;'>🔍</h1>
            <h3>Instant Prediction</h3>
            <p style='margin-top: 1rem;'>
                Enter applicant details and get real-time loan approval predictions 
                with AI-powered accuracy
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown("""
        <div class='feature-card' style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);'>
            <h1 style='font-size: 3rem;'>🧠</h1>
            <h3>AI Explanations</h3>
            <p style='margin-top: 1rem;'>
                Understand why decisions are made with SHAP visualizations 
                and transparent feature analysis
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col_c:
        st.markdown("""
        <div class='feature-card' style='background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);'>
            <h1 style='font-size: 3rem;'>📈</h1>
            <h3>Advanced Analytics</h3>
            <p style='margin-top: 1rem;'>
                View comprehensive dashboards with trends, risk analysis, 
                and detailed performance metrics
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.divider()

    # Additional Features
    st.markdown("### ✨ More Capabilities")
    
    col_d, col_e, col_f = st.columns(3)

    with col_d:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); 
                    padding: 1.5rem; border-radius: 12px; color: white; text-align: center;'>
            <h1 style='font-size: 2.5rem; margin: 0;'>📊</h1>
            <h4 style='margin: 0.5rem 0;'>Bulk Predictions</h4>
            <p>Upload CSV files to process multiple applications at once</p>
        </div>
        """, unsafe_allow_html=True)

    with col_e:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); 
                    padding: 1.5rem; border-radius: 12px; color: #333; text-align: center;'>
            <h1 style='font-size: 2.5rem; margin: 0;'>💳</h1>
            <h4 style='margin: 0.5rem 0;'>Credit Scoring</h4>
            <p>FICO/CIBIL credit score integration (300-850 range)</p>
        </div>
        """, unsafe_allow_html=True)

    with col_f:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%); 
                    padding: 1.5rem; border-radius: 12px; color: #333; text-align: center;'>
            <h1 style='font-size: 2.5rem; margin: 0;'>📋</h1>
            <h4 style='margin: 0.5rem 0;'>History Tracking</h4>
            <p>Complete audit trail of all predictions and decisions</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.divider()

    # Model Information
    if model_package:
        accuracy = model_package['accuracy'] * 100
        st.markdown(f"""
        <div class='model-info'>
            <h2 style='margin: 0;'>🤖 AI Model Information</h2>
            <div style='margin-top: 1.5rem;'>
                <h1 style='font-size: 3.5rem; margin: 0;'>{accuracy:.1f}%</h1>
                <p style='font-size: 1.2rem; margin-top: 0.5rem;'>Model Accuracy</p>
            </div>
            <div style='margin-top: 1.5rem; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1rem;'>
                <div>
                    <h3 style='margin: 0;'>200</h3>
                    <p style='opacity: 0.9;'>Decision Trees</p>
                </div>
                <div>
                    <h3 style='margin: 0;'>11</h3>
                    <p style='opacity: 0.9;'>Input Features</p>
                </div>
                <div>
                    <h3 style='margin: 0;'>SHAP</h3>
                    <p style='opacity: 0.9;'>Explainability</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.error("⚠️ Model not loaded. Please run `python train_model.py` first.")

    st.markdown("<br>", unsafe_allow_html=True)
    st.divider()

    # Feature List
    st.markdown("### 📝 Prediction Features")
    
    col_feat1, col_feat2 = st.columns(2)
    
    with col_feat1:
        st.markdown("""
        #### Personal Information
        - 👥 **Gender** - Male, Female
        - 💑 **Marital Status** - Married, Single
        - 👨‍👩‍👧‍👦 **Dependents** - 0, 1, 2, 3+
        - 🎓 **Education** - 13 degree categories from High School to PhD
        - 💼 **Employment** - Employed, Self-Employed
        """)
    
    with col_feat2:
        st.markdown("""
        #### Financial & Property Details
        - 💰 **Applicant Income** - Monthly income
        - 👥 **Co-applicant Income** - Co-borrower income
        - 🏦 **Loan Amount** - Requested loan value
        - 📅 **Loan Term** - Repayment duration (12-360 months)
        - 💳 **Credit Score** - FICO/CIBIL score (300-850)
        - 🏠 **Property Type** - 9 property categories with documents
        """)

    st.markdown("<br>", unsafe_allow_html=True)
    st.divider()
    
    # Call to Action
    st.markdown("""
    <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                padding: 2rem; border-radius: 15px; text-align: center; color: white;'>
        <h2 style='margin: 0;'>Ready to Get Started?</h2>
        <p style='margin-top: 1rem; font-size: 1.1rem;'>
            Navigate to the <strong>Predict</strong> page to make your first loan approval prediction!
        </p>
    </div>
    """, unsafe_allow_html=True)


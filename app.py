import streamlit as st

st.set_page_config(
    page_title="AI Credit Risk Assessment",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Global custom CSS for modern UI
st.markdown("""
<style>
/* Main theme colors */
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Button styling */
.stButton>button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.5rem 1rem;
    font-weight: 600;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}

.stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(0,0,0,0.3);
}

/* Form styling */
.stForm {
    border: 2px solid #667eea;
    border-radius: 15px;
    padding: 2rem;
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
}

/* Metric styling */
[data-testid="stMetricValue"] {
    font-size: 2rem;
    font-weight: 800;
    color: #667eea;
}

/* Divider */
hr {
    margin: 2rem 0;
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent, #667eea, transparent);
}

/* Headers */
h1, h2, h3 {
    font-weight: 700;
}

/* Cards */
.element-container {
    transition: transform 0.2s ease;
}

/* Success/Error boxes */
.stSuccess, .stError, .stWarning, .stInfo {
    border-radius: 10px;
    padding: 1rem;
}
</style>
""", unsafe_allow_html=True)

import joblib
import os

MODEL_PATH = "models/credit_model.pkl"


@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        return None
    return joblib.load(MODEL_PATH)


model_package = load_model()

# ── Auth gate ─────────────────────────────────────────────
if not st.session_state.get("logged_in"):
    from pages_app.auth import show_auth
    show_auth()
    st.stop()

# ── User is logged in from here ───────────────────────────
user = st.session_state["user"]
is_admin = user.get("is_admin", False)
user_id = user["id"]

# ── Sidebar ───────────────────────────────────────────────
st.sidebar.markdown("""
<div style='text-align: center; padding: 1rem; background: rgba(255,255,255,0.1); 
            border-radius: 10px; margin-bottom: 1rem;'>
    <h1 style='margin: 0; font-size: 2rem;'>🏦</h1>
    <h3 style='margin: 0.5rem 0 0 0;'>Credit Risk AI</h3>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown(f"""
<div style='text-align: center; background: rgba(255,255,255,0.1); 
            padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem;'>
    <p style='margin: 0; font-size: 1.1rem;'>👤 <strong>{user['username']}</strong></p>
    {'<p style="margin: 0.25rem 0 0 0; font-size: 0.9rem;">🛡️ Administrator</p>' if is_admin else ''}
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

if is_admin:
    nav_options = ["🏠 Home", "🔍 Predict", "📊 Bulk Predict", "📊 EDA", "📋 History", "📈 Analytics", "👤 Profile", "🛡️ Admin Panel"]
else:
    nav_options = ["🏠 Home", "🔍 Predict", "📊 Bulk Predict", "📋 History", "📈 Analytics", "👤 Profile"]

page = st.sidebar.radio(
    "Navigate",
    nav_options,
    label_visibility="collapsed"
)

if model_package:
    acc = model_package.get("accuracy", 0)
    st.sidebar.markdown(f"""
    <div style='background: rgba(46, 204, 113, 0.2); padding: 1rem; 
                border-radius: 8px; border-left: 4px solid #2ecc71;'>
        <p style='margin: 0; font-weight: bold;'>✅ Model Active</p>
        <p style='margin: 0.5rem 0 0 0; font-size: 1.2rem;'>Accuracy: {acc*100:.1f}%</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.sidebar.markdown("""
    <div style='background: rgba(231, 76, 60, 0.2); padding: 1rem; 
                border-radius: 8px; border-left: 4px solid #e74c3c;'>
        <p style='margin: 0; font-weight: bold;'>⚠️ Model Missing</p>
        <p style='margin: 0.5rem 0 0 0; font-size: 0.9rem;'>Run train_model.py</p>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout", use_container_width=True, type="primary"):
    st.session_state.clear()
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.caption("🤖 Explainable AI · Credit Risk Assessment")
st.sidebar.caption("⚡ Powered by Random Forest & SHAP")
st.sidebar.caption("📊 Version 3.0 - Enhanced UI")

# ── Page routing ──────────────────────────────────────────

if page == "🏠 Home":
    from pages_app.home import show_home
    show_home(model_package)

elif page == "🔍 Predict":
    from pages_app.predict import show_predict
    show_predict(model_package, user_id=user_id)

elif page == "📊 Bulk Predict":
    from pages_app.bulk_predict import show_bulk_predict
    show_bulk_predict(model_package, user_id=user_id)

elif page == "📊 EDA" and is_admin:
    from pages_app.eda_page import show_eda_page
    show_eda_page()

elif page == "📋 History":
    from pages_app.history import show_history
    show_history(user_id=user_id)

elif page == "📈 Analytics":
    from pages_app.analytics import show_analytics
    show_analytics(user_id=user_id)

elif page == "👤 Profile":
    from pages_app.profile import show_profile_page
    show_profile_page()

elif page == "🛡️ Admin Panel" and is_admin:
    from pages_app.admin import show_admin_page
    show_admin_page()

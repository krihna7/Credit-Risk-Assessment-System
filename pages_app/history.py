import streamlit as st
import pandas as pd
from database import get_predictions_by_user, delete_user_predictions


def show_history(user_id: int):
    st.title("📋 My Prediction History")
    st.markdown("All your past loan approval predictions.")
    st.divider()

    df = get_predictions_by_user(user_id)

    if df.empty:
        st.info("You haven't made any predictions yet. Go to the **Predict** page to get started.")
        return

    # ── KPI Cards ─────────────────────────────────────────
    total = len(df)
    approved = len(df[df["prediction"] == "Approved"])
    rejected = len(df[df["prediction"] == "Rejected"])
    approval_rate = approved / total * 100
    avg_risk = df["risk_score"].mean()

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("📁 Total Records", total)
    c2.metric("✅ Approved", approved)
    c3.metric("❌ Rejected", rejected)
    c4.metric("📊 Approval Rate", f"{approval_rate:.1f}%")
    c5.metric("⚠️ Avg Risk Score", f"{avg_risk:.1f}")

    st.divider()

    # ── Filters ───────────────────────────────────────────
    st.subheader("🔎 Filter Records")
    col1, col2, col3 = st.columns(3)

    with col1:
        filter_pred = st.selectbox("Result", ["All", "Approved", "Rejected"])
    
    with col2:
        # Simplified Property Area filter
        filter_area = st.selectbox(
            "Property Area",
            ["All", "Urban", "Semiurban", "Rural"]
        )
    
    with col3:
        # Credit History with ranges
        filter_credit = st.selectbox(
            "Credit Score Range",
            [
                "All",
                "300-549 (Very Poor)",
                "550-599 (Poor)",
                "600-649 (Below Average)",
                "650-699 (Fair)",
                "700-749 (Good)",
                "750-799 (Very Good)",
                "800-900 (Excellent)"
            ]
        )

    # Apply filters
    filtered = df.copy()
    
    # Result filter
    if filter_pred != "All":
        filtered = filtered[filtered["prediction"] == filter_pred]
    
    # Property Area filter - extract base area name
    if filter_area != "All":
        # Handle both simple and detailed property area formats
        filtered = filtered[
            filtered["property_area"].str.contains(filter_area, case=False, na=False) |
            (filtered["property_area"] == filter_area)
        ]
    
    # Credit History filter by ranges
    if filter_credit != "All":
        if "300-549" in filter_credit:
            filtered = filtered[(filtered["credit_history"] >= 300) & (filtered["credit_history"] <= 549)]
        elif "550-599" in filter_credit:
            filtered = filtered[(filtered["credit_history"] >= 550) & (filtered["credit_history"] <= 599)]
        elif "600-649" in filter_credit:
            filtered = filtered[(filtered["credit_history"] >= 600) & (filtered["credit_history"] <= 649)]
        elif "650-699" in filter_credit:
            filtered = filtered[(filtered["credit_history"] >= 650) & (filtered["credit_history"] <= 699)]
        elif "700-749" in filter_credit:
            filtered = filtered[(filtered["credit_history"] >= 700) & (filtered["credit_history"] <= 749)]
        elif "750-799" in filter_credit:
            filtered = filtered[(filtered["credit_history"] >= 750) & (filtered["credit_history"] <= 799)]
        elif "800-900" in filter_credit:
            filtered = filtered[(filtered["credit_history"] >= 800) & (filtered["credit_history"] <= 900)]

    st.caption(f"Showing **{len(filtered)}** of **{total}** records")
    st.divider()

    # ── Table ─────────────────────────────────────────────
    display_cols = [
        "id", "loan_type", "gender", "married", "education", "self_employed",
        "applicant_income", "coapplicant_income", "loan_amount",
        "loan_term", "credit_history", "property_area",
        "prediction", "probability", "risk_score", "created_at"
    ]
    display_cols = [c for c in display_cols if c in filtered.columns]

    display_df = filtered[display_cols].rename(columns={
        "id": "ID",
        "loan_type": "Loan Type",
        "gender": "Gender", 
        "married": "Married",
        "education": "Education", 
        "self_employed": "Self Employed",
        "applicant_income": "Income (₹)", 
        "coapplicant_income": "Co-Income (₹)",
        "loan_amount": "Loan Amt", 
        "loan_term": "Term (mo)",
        "credit_history": "Credit Score", 
        "property_area": "Area",
        "prediction": "Result", 
        "probability": "Approval %",
        "risk_score": "Risk Score", 
        "created_at": "Date & Time"
    })

    def color_result(val):
        if val == "Approved":
            return "background-color: #d4edda; color: #155724; font-weight: bold"
        elif val == "Rejected":
            return "background-color: #f8d7da; color: #721c24; font-weight: bold"
        return ""

    def color_risk(val):
        try:
            v = float(val)
            if v < 40:
                return "color: #27ae60; font-weight: bold"
            elif v < 70:
                return "color: #e67e22; font-weight: bold"
            else:
                return "color: #e74c3c; font-weight: bold"
        except Exception:
            return ""
    
    def color_credit_score(val):
        try:
            v = float(val)
            if v >= 800:
                return "background-color: #d4edda; color: #155724; font-weight: bold"  # Excellent
            elif v >= 750:
                return "background-color: #d1ecf1; color: #0c5460; font-weight: bold"  # Very Good
            elif v >= 700:
                return "background-color: #d1f2eb; color: #004085; font-weight: bold"  # Good
            elif v >= 650:
                return "background-color: #fff3cd; color: #856404; font-weight: bold"  # Fair
            elif v >= 600:
                return "background-color: #ffe5d0; color: #cc5200; font-weight: bold"  # Below Average
            elif v >= 550:
                return "background-color: #f8d7da; color: #721c24; font-weight: bold"  # Poor
            else:
                return "background-color: #e74c3c; color: white; font-weight: bold"    # Very Poor
        except Exception:
            return ""

    styled = (
        display_df.style
        .applymap(color_result, subset=["Result"])
        .applymap(color_risk, subset=["Risk Score"])
        .applymap(color_credit_score, subset=["Credit Score"])
        .format({
            "Approval %": "{:.1%}",
            "Risk Score": "{:.1f}",
            "Income (₹)": "{:,.0f}",
            "Co-Income (₹)": "{:,.0f}",
            "Loan Amt": "{:,.0f}",
            "Credit Score": lambda x: f"{int(x)}" if pd.notna(x) else ""
        })
    )

    st.dataframe(styled, use_container_width=True, height=420)

    # ── Risk Breakdown ────────────────────────────────────
    st.divider()
    
    col_break1, col_break2 = st.columns(2)
    
    with col_break1:
        st.subheader("⚠️ Risk Score Breakdown")
        low = len(filtered[filtered["risk_score"] < 40])
        mid = len(filtered[(filtered["risk_score"] >= 40) & (filtered["risk_score"] < 70)])
        high = len(filtered[filtered["risk_score"] >= 70])

        r1, r2, r3 = st.columns(3)
        r1.success(f"🟢 Low Risk\n(< 40)\n**{low}**")
        r2.warning(f"🟠 Medium Risk\n(40–70)\n**{mid}**")
        r3.error(f"🔴 High Risk\n(> 70)\n**{high}**")
    
    with col_break2:
        st.subheader("💳 Credit Score Distribution")
        
        # Calculate credit score distribution
        very_poor = len(filtered[(filtered["credit_history"] >= 300) & (filtered["credit_history"] < 550)])
        poor = len(filtered[(filtered["credit_history"] >= 550) & (filtered["credit_history"] < 600)])
        below_avg = len(filtered[(filtered["credit_history"] >= 600) & (filtered["credit_history"] < 650)])
        fair = len(filtered[(filtered["credit_history"] >= 650) & (filtered["credit_history"] < 700)])
        good = len(filtered[(filtered["credit_history"] >= 700) & (filtered["credit_history"] < 750)])
        very_good = len(filtered[(filtered["credit_history"] >= 750) & (filtered["credit_history"] < 800)])
        excellent = len(filtered[filtered["credit_history"] >= 800])
        
        c1, c2 = st.columns(2)
        with c1:
            st.metric("🔴 Very Poor (300-549)", very_poor)
            st.metric("⚠️ Poor (550-599)", poor)
            st.metric("📊 Below Avg (600-649)", below_avg)
            st.metric("💡 Fair (650-699)", fair)
        
        with c2:
            st.metric("✅ Good (700-749)", good)
            st.metric("⭐ Very Good (750-799)", very_good)
            st.metric("🌟 Excellent (800-900)", excellent)

    # ── Export & Delete ───────────────────────────────────
    st.divider()
    col_a, col_b = st.columns(2)

    with col_a:
        csv = filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download Filtered Data as CSV",
            data=csv,
            file_name="my_prediction_history.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col_b:
        if st.button("🗑️ Clear My Records", use_container_width=True, type="secondary"):
            st.session_state["confirm_delete"] = True

    if st.session_state.get("confirm_delete"):
        st.warning("⚠️ This will permanently delete all **your** prediction records.")
        col_yes, col_no = st.columns(2)
        if col_yes.button("✅ Yes, Delete Mine", type="primary"):
            delete_user_predictions(user_id)
            st.session_state["confirm_delete"] = False
            st.success("Your records have been deleted.")
            st.rerun()
        if col_no.button("❌ Cancel"):
            st.session_state["confirm_delete"] = False
            st.rerun()

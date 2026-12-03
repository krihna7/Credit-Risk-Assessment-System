import streamlit as st
import re
from database import change_password, update_user_email, get_user_by_id


def _validate_password(password: str) -> str | None:
    """Password validation."""
    if len(password) < 8:
        return "Password must be at least 8 characters."
    if not re.search(r"[A-Z]", password):
        return "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return "Password must contain at least one lowercase letter."
    if not re.search(r"\d", password):
        return "Password must contain at least one number."
    if not re.search(r"[!@#$%^&*()\-_=+\[\]{};:'\",.<>?/\\|`~]", password):
        return "Password must contain at least one special character."
    return None


def _validate_email(email: str) -> str | None:
    """Email validation."""
    pattern = r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, email):
        return "Enter a valid email address."
    return None


def show_profile_page():
    st.title("👤 My Profile")
    st.markdown("Manage your account settings and preferences")
    st.divider()
    
    user = st.session_state.get("user", {})
    if not user:
        st.error("Not logged in")
        return
    
    user_id = user["id"]
    
    # Fetch latest user data
    user_data = get_user_by_id(user_id)
    if not user_data:
        st.error("User not found")
        return
    
    # Profile overview
    st.subheader("📋 Account Information")
    col1, col2 = st.columns(2)
    
    with col1:
        st.info(f"**Username:** {user_data['username']}")
        st.info(f"**Email:** {user_data['email']}")
    
    with col2:
        st.info(f"**User ID:** {user_data['id']}")
        st.info(f"**Role:** {'🛡️ Administrator' if user_data['is_admin'] else '👤 Regular User'}")
    
    st.divider()
    
    # Change email
    st.subheader("📧 Update Email")
    with st.form("change_email_form"):
        new_email = st.text_input("New Email Address", placeholder="user@example.com")
        submit_email = st.form_submit_button("Update Email", type="primary")
    
    if submit_email:
        if not new_email:
            st.error("Please enter an email address")
        else:
            err = _validate_email(new_email)
            if err:
                st.error(err)
            else:
                result = update_user_email(user_id, new_email)
                if result["success"]:
                    st.success(result["message"])
                    # Update session
                    st.session_state["user"]["email"] = new_email.strip().lower()
                    st.rerun()
                else:
                    st.error(result["message"])
    
    st.divider()
    
    # Change password
    st.subheader("🔒 Change Password")
    with st.form("change_password_form"):
        current_password = st.text_input("Current Password", type="password")
        new_password = st.text_input("New Password", type="password", 
                                     placeholder="Min 8 chars, upper+lower+number+special")
        confirm_password = st.text_input("Confirm New Password", type="password")
        
        st.caption("🔒 Password must be 8+ characters with uppercase, lowercase, a number, and a special character.")
        
        submit_password = st.form_submit_button("Change Password", type="primary")
    
    if submit_password:
        errors = []
        
        if not all([current_password, new_password, confirm_password]):
            errors.append("Please fill in all password fields.")
        else:
            # Validate current password
            from database import login_user
            if not login_user(user_data['username'], current_password):
                errors.append("Current password is incorrect.")
            
            # Validate new password
            err = _validate_password(new_password)
            if err:
                errors.append(err)
            
            # Check match
            if new_password != confirm_password:
                errors.append("New passwords do not match.")
            
            # Check not same as current
            if current_password == new_password:
                errors.append("New password must be different from current password.")
        
        if errors:
            for msg in errors:
                st.error(f"❌ {msg}")
        else:
            if change_password(user_id, new_password):
                st.success("✅ Password changed successfully!")
            else:
                st.error("❌ Failed to change password. Please try again.")
    
    st.divider()
    
    # Account statistics
    from database import get_predictions_by_user
    
    st.subheader("📊 My Activity")
    predictions = get_predictions_by_user(user_id)
    
    if not predictions.empty:
        col1, col2, col3, col4 = st.columns(4)
        
        total = len(predictions)
        approved = len(predictions[predictions['prediction'] == 'Approved'])
        rejected = len(predictions[predictions['prediction'] == 'Rejected'])
        approval_rate = (approved / total * 100) if total > 0 else 0
        
        col1.metric("Total Predictions", total)
        col2.metric("✅ Approved", approved)
        col3.metric("❌ Rejected", rejected)
        col4.metric("Approval Rate", f"{approval_rate:.1f}%")
        
        # Recent activity
        st.write("**Recent Predictions:**")
        recent = predictions.head(5)[['prediction', 'probability', 'risk_score', 'created_at']]
        st.dataframe(recent, use_container_width=True)
    else:
        st.info("No predictions yet. Visit the **Predict** page to get started!")
    
    st.divider()
    
    # Danger zone
    st.subheader("⚠️ Danger Zone")
    st.warning("**Warning:** These actions cannot be undone!")
    
    from database import delete_user_predictions
    
    if predictions.empty:
        st.info("No data to delete")
    else:
        if st.button("🗑️ Delete All My Predictions", type="secondary"):
            st.session_state["confirm_delete_my_data"] = True
        
        if st.session_state.get("confirm_delete_my_data"):
            st.error(f"⚠️ This will permanently delete all {len(predictions)} of your predictions!")
            col_y, col_n = st.columns(2)
            
            if col_y.button("✅ Yes, Delete All", type="primary"):
                delete_user_predictions(user_id)
                st.session_state["confirm_delete_my_data"] = False
                st.success("All your predictions have been deleted")
                st.rerun()
            
            if col_n.button("❌ Cancel"):
                st.session_state["confirm_delete_my_data"] = False
                st.rerun()

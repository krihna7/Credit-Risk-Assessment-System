import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from database import (
    get_all_users, get_all_predictions, delete_user_predictions, 
    delete_all_predictions, update_user_admin_status, delete_user
)


def show_admin_page():
    st.title("🛡️ Admin Dashboard")
    st.write("System overview and management")
    
    # Check if user is admin
    if not st.session_state.get('user', {}).get('is_admin', False):
        st.error("🚫 Access Denied: Admin privileges required")
        return
    
    # Get data
    users = get_all_users()
    predictions = get_all_predictions()
    
    # Tabs for different admin functions
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Overview", 
        "👥 User Management", 
        "🔍 All Predictions",
        "📈 Advanced Analytics",
        "⚙️ System Settings"
    ])
    
    with tab1:
        st.header("System Overview")
        
        # KPIs
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Users", len(users))
        with col2:
            st.metric("Total Predictions", len(predictions))
        with col3:
            approved = predictions[predictions['prediction'] == 'Approved'] if not predictions.empty else pd.DataFrame()
            st.metric("Approved", len(approved))
        with col4:
            rejected = predictions[predictions['prediction'] == 'Rejected'] if not predictions.empty else pd.DataFrame()
            st.metric("Rejected", len(rejected))
        
        # Recent activity
        st.subheader("Recent Predictions")
        if not predictions.empty:
            recent = predictions.nlargest(10, 'created_at')[['username', 'prediction', 'probability', 'risk_score', 'created_at']]
            st.dataframe(recent, use_container_width=True)
        else:
            st.info("No predictions yet")
    
    with tab2:
        st.header("👥 User Management")
        
        if not users.empty:
            # User list with actions
            st.subheader("Registered Users")
            
            for idx, user in users.iterrows():
                with st.expander(f"👤 {user['username']} {'🛡️' if user['is_admin'] else ''} - {user['email']}"):
                    col1, col2, col3 = st.columns(3)
                    
                    col1.write(f"**User ID:** {user['id']}")
                    col1.write(f"**Email:** {user['email']}")
                    col1.write(f"**Admin:** {'Yes' if user['is_admin'] else 'No'}")
                    col1.write(f"**Joined:** {user['created_at']}")
                    
                    col2.write(f"**Total Predictions:** {user['total_queries']}")
                    
                    # User-specific predictions
                    user_preds = predictions[predictions['username'] == user['username']]
                    if not user_preds.empty:
                        approved_count = len(user_preds[user_preds['prediction'] == 'Approved'])
                        rejected_count = len(user_preds[user_preds['prediction'] == 'Rejected'])
                        col2.write(f"**Approved:** {approved_count}")
                        col2.write(f"**Rejected:** {rejected_count}")
                        col2.write(f"**Approval Rate:** {(approved_count/(approved_count+rejected_count)*100):.1f}%")
                    
                    # Action buttons
                    col3.write("**Actions:**")
                    
                    # Toggle admin status (can't modify own status)
                    current_admin = st.session_state.get('user', {})
                    if user['username'] != current_admin.get('username'):
                        if col3.button(
                            f"{'Remove Admin' if user['is_admin'] else 'Make Admin'}", 
                            key=f"admin_{user['id']}",
                            type="secondary"
                        ):
                            update_user_admin_status(user['id'], not user['is_admin'])
                            st.success(f"Updated {user['username']} admin status")
                            st.rerun()
                        
                        # Delete user predictions
                        if user['total_queries'] > 0:
                            if col3.button(
                                "🗑️ Clear Predictions", 
                                key=f"clear_{user['id']}",
                                type="secondary"
                            ):
                                delete_user_predictions(user['id'])
                                st.success(f"Cleared predictions for {user['username']}")
                                st.rerun()
                        
                        # Delete user account
                        if col3.button(
                            "⚠️ Delete User", 
                            key=f"delete_{user['id']}",
                            type="primary"
                        ):
                            st.session_state[f"confirm_delete_user_{user['id']}"] = True
                        
                        # Confirmation dialog
                        if st.session_state.get(f"confirm_delete_user_{user['id']}"):
                            st.warning(f"⚠️ Permanently delete user **{user['username']}** and all their data?")
                            col_y, col_n = st.columns(2)
                            if col_y.button("✅ Yes, Delete", key=f"yes_del_{user['id']}"):
                                delete_user(user['id'])
                                st.session_state[f"confirm_delete_user_{user['id']}"] = False
                                st.success(f"User {user['username']} deleted")
                                st.rerun()
                            if col_n.button("❌ Cancel", key=f"no_del_{user['id']}"):
                                st.session_state[f"confirm_delete_user_{user['id']}"] = False
                                st.rerun()
                    else:
                        col3.info("Cannot modify your own account")
            
            # User statistics summary
            st.divider()
            st.subheader("📊 User Activity Summary")
            if not predictions.empty:
                user_predictions = predictions.groupby('username').size().reset_index(name='prediction_count')
                user_predictions = user_predictions.sort_values('prediction_count', ascending=False)
                st.dataframe(user_predictions, use_container_width=True)
        else:
            st.info("No users found")
    
    with tab3:
        st.header("All Predictions")
        
        if not predictions.empty:
            # Filters
            col1, col2, col3 = st.columns(3)
            with col1:
                selected_user = st.selectbox("Filter by User", ["All"] + list(predictions['username'].unique()))
            with col2:
                selected_result = st.selectbox("Filter by Result", ["All", "Approved", "Rejected"])
            with col3:
                selected_area = st.selectbox("Filter by Property Area", ["All"] + list(predictions['property_area'].unique()))
            
            # Apply filters
            filtered_predictions = predictions.copy()
            if selected_user != "All":
                filtered_predictions = filtered_predictions[filtered_predictions['username'] == selected_user]
            if selected_result != "All":
                filtered_predictions = filtered_predictions[filtered_predictions['prediction'] == selected_result]
            if selected_area != "All":
                filtered_predictions = filtered_predictions[filtered_predictions['property_area'] == selected_area]
            
            # Display filtered data
            st.write(f"Showing {len(filtered_predictions)} predictions")
            st.dataframe(filtered_predictions, use_container_width=True)
            
            # Export option
            csv = filtered_predictions.to_csv(index=False)
            st.download_button(
                label="📥 Download as CSV",
                data=csv,
                file_name="all_predictions.csv",
                mime="text/csv"
            )
            
            # Analytics for filtered data
            st.subheader("Analytics")
            col1, col2 = st.columns(2)
            
            with col1:
                # Predictions per user
                user_counts = filtered_predictions.groupby('username').size().reset_index(name='count')
                st.write("Predictions per User")
                st.bar_chart(user_counts.set_index('username'))
            
            with col2:
                # Approval rate per user
                approval_rate = filtered_predictions.groupby('username')['prediction'].apply(
                    lambda x: (x == 'Approved').mean() * 100
                ).reset_index(name='approval_rate')
                st.write("Approval Rate per User (%)")
                st.bar_chart(approval_rate.set_index('username'))
        else:
            st.info("No predictions found")
    
    with tab4:
        st.header("📈 Advanced Analytics")
        
        if not predictions.empty:
            # Time series analysis
            st.subheader("📅 Predictions Over Time")
            predictions['date'] = pd.to_datetime(predictions['created_at']).dt.date
            daily_preds = predictions.groupby('date').size().reset_index(name='count')
            
            fig, ax = plt.subplots(figsize=(10, 4))
            ax.plot(daily_preds['date'], daily_preds['count'], marker='o', linewidth=2, color='#3498db')
            ax.set_xlabel('Date')
            ax.set_ylabel('Number of Predictions')
            ax.set_title('Daily Prediction Volume')
            plt.xticks(rotation=45)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
            
            st.divider()
            
            # Risk score analysis
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🎯 Risk Score Analysis")
                fig, ax = plt.subplots(figsize=(6, 4))
                ax.hist(predictions['risk_score'], bins=20, color='#e74c3c', edgecolor='white', alpha=0.7)
                ax.axvline(predictions['risk_score'].mean(), color='black', linestyle='--', linewidth=2, label='Mean')
                ax.set_xlabel('Risk Score')
                ax.set_ylabel('Frequency')
                ax.set_title('Risk Score Distribution')
                ax.legend()
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
                
                st.metric("Average Risk Score", f"{predictions['risk_score'].mean():.1f}")
                st.metric("Median Risk Score", f"{predictions['risk_score'].median():.1f}")
            
            with col2:
                st.subheader("💰 Loan Amount vs Risk")
                fig, ax = plt.subplots(figsize=(6, 4))
                scatter = ax.scatter(predictions['loan_amount'], predictions['risk_score'], 
                                   c=predictions['prediction'].map({'Approved': '#2ecc71', 'Rejected': '#e74c3c'}),
                                   alpha=0.6, s=50)
                ax.set_xlabel('Loan Amount')
                ax.set_ylabel('Risk Score')
                ax.set_title('Loan Amount vs Risk Score')
                
                # Custom legend
                from matplotlib.patches import Patch
                legend_elements = [
                    Patch(facecolor='#2ecc71', label='Approved'),
                    Patch(facecolor='#e74c3c', label='Rejected')
                ]
                ax.legend(handles=legend_elements)
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            
            st.divider()
            
            # Income analysis
            st.subheader("📊 Income Distribution Analysis")
            col3, col4 = st.columns(2)
            
            with col3:
                fig, ax = plt.subplots(figsize=(6, 4))
                ax.hist(predictions['applicant_income'], bins=20, color='#9b59b6', edgecolor='white', alpha=0.7)
                ax.set_xlabel('Applicant Income')
                ax.set_ylabel('Frequency')
                ax.set_title('Applicant Income Distribution')
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            
            with col4:
                # Approval rate by income bracket
                predictions['income_bracket'] = pd.cut(predictions['applicant_income'], 
                                                      bins=[0, 3000, 5000, 7000, 100000],
                                                      labels=['Low', 'Medium', 'High', 'Very High'])
                bracket_approval = predictions.groupby(['income_bracket', 'prediction']).size().unstack(fill_value=0)
                
                fig, ax = plt.subplots(figsize=(6, 4))
                bracket_approval.plot(kind='bar', ax=ax, color=['#e74c3c', '#2ecc71'], stacked=False)
                ax.set_xlabel('Income Bracket')
                ax.set_ylabel('Count')
                ax.set_title('Approval by Income Bracket')
                ax.legend(title='Decision')
                plt.xticks(rotation=45)
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            
            st.divider()
            
            # Credit history impact
            st.subheader("📜 Credit History Impact")
            credit_stats = predictions.groupby('credit_history').agg({
                'prediction': lambda x: (x == 'Approved').mean() * 100,
                'risk_score': 'mean',
                'loan_amount': 'mean'
            }).round(2)
            credit_stats.columns = ['Approval Rate (%)', 'Avg Risk Score', 'Avg Loan Amount']
            st.dataframe(credit_stats, use_container_width=True)
            
        else:
            st.info("No prediction data available for analytics")
    
    with tab5:
        st.header("⚙️ System Settings & Maintenance")
        
        # Database statistics
        st.subheader("💾 Database Information")
        col1, col2, col3 = st.columns(3)
        
        import os
        db_path = "database/credit_risk.db"
        if os.path.exists(db_path):
            db_size = os.path.getsize(db_path) / 1024  # KB
            col1.metric("Database Size", f"{db_size:.2f} KB")
        
        col2.metric("Total Records", len(predictions))
        col3.metric("Total Users", len(users))
        
        st.divider()
        
        # Data export
        st.subheader("📤 Data Export")
        col_e1, col_e2 = st.columns(2)
        
        with col_e1:
            if not users.empty:
                users_csv = users.to_csv(index=False)
                st.download_button(
                    "📥 Export All Users",
                    data=users_csv,
                    file_name="all_users.csv",
                    mime="text/csv",
                    use_container_width=True
                )
        
        with col_e2:
            if not predictions.empty:
                predictions_csv = predictions.to_csv(index=False)
                st.download_button(
                    "📥 Export All Predictions",
                    data=predictions_csv,
                    file_name="all_predictions.csv",
                    mime="text/csv",
                    use_container_width=True
                )
        
        st.divider()
        
        # Dangerous operations
        st.subheader("⚠️ Danger Zone")
        st.warning("⚠️ These actions are **irreversible**. Use with extreme caution!")
        
        col_d1, col_d2 = st.columns(2)
        
        with col_d1:
            if st.button("🗑️ Delete All Predictions", type="primary", use_container_width=True):
                st.session_state["confirm_delete_all_preds"] = True
            
            if st.session_state.get("confirm_delete_all_preds"):
                st.error("⚠️ This will delete ALL predictions permanently!")
                col_y, col_n = st.columns(2)
                if col_y.button("✅ Confirm Delete All", key="confirm_del_all"):
                    delete_all_predictions()
                    st.session_state["confirm_delete_all_preds"] = False
                    st.success("All predictions deleted")
                    st.rerun()
                if col_n.button("❌ Cancel", key="cancel_del_all"):
                    st.session_state["confirm_delete_all_preds"] = False
                    st.rerun()
        
        with col_d2:
            st.info("💡 **Tip:** Export data before performing destructive operations")
        
        st.divider()
        
        # System info
        st.subheader("🖥️ System Information")
        import sys
        import platform
        
        info_data = {
            "Python Version": sys.version.split()[0],
            "Platform": platform.system(),
            "Machine": platform.machine(),
        }
        
        for key, value in info_data.items():
            st.write(f"**{key}:** {value}")

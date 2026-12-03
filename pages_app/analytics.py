import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from database import get_all_predictions, get_predictions_by_user
from datetime import datetime, timedelta


def show_analytics(user_id: int = None):
    # Custom CSS for modern UI
    st.markdown("""
    <style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        box-shadow: 0 8px 20px rgba(0,0,0,0.15);
    }
    .chart-container {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin: 1rem 0;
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
    
    if user_id is None:
        st.title("📈 Advanced Analytics Dashboard")
        st.markdown("### 📊 Comprehensive insights and trends from all loan applications")
    else:
        st.title("📈 My Personal Analytics")
        st.markdown("### 🎯 Your loan application insights and performance metrics")
    st.divider()

    df = get_predictions_by_user(user_id) if user_id else get_all_predictions()

    if df.empty:
        st.info("📭 No prediction data yet. Make some predictions first to see analytics.")
        return

    # ── KPIs ──────────────────────────────────────────────
    total = len(df)
    approved = len(df[df["prediction"] == "Approved"])
    rejected = len(df[df["prediction"] == "Rejected"])
    approval_rate = (approved / total * 100) if total > 0 else 0
    avg_risk = df["risk_score"].mean()
    avg_loan = df["loan_amount"].mean()
    avg_income = df["applicant_income"].mean()

    st.markdown("### 📊 Key Performance Indicators")
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    
    c1.markdown(f"""
    <div class='metric-card'>
        <h4>📝 Total</h4>
        <h2>{total}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    c2.markdown(f"""
    <div class='metric-card' style='background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);'>
        <h4>✅ Approved</h4>
        <h2>{approved}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    c3.markdown(f"""
    <div class='metric-card' style='background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);'>
        <h4>❌ Rejected</h4>
        <h2>{rejected}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    c4.markdown(f"""
    <div class='metric-card' style='background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);'>
        <h4>📈 Rate</h4>
        <h2>{approval_rate:.1f}%</h2>
    </div>
    """, unsafe_allow_html=True)
    
    c5.markdown(f"""
    <div class='metric-card' style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);'>
        <h4>⚠️ Avg Risk</h4>
        <h2>{avg_risk:.1f}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    c6.markdown(f"""
    <div class='metric-card' style='background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);'>
        <h4>💰 Avg Loan</h4>
        <h2>₹{avg_loan:.0f}K</h2>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.divider()
    
    # ── Loan Type Summary ────────────────────────────────
    if "loan_type" in df.columns and df["loan_type"].notna().sum() > 0:
        st.markdown("### 🏦 Loan Type Summary")
        
        loan_type_summary = df.groupby("loan_type").agg({
            'id': 'count',
            'prediction': lambda x: (x == 'Approved').sum(),
            'loan_amount': 'mean',
            'risk_score': 'mean'
        }).rename(columns={
            'id': 'Total Applications',
            'prediction': 'Approved',
            'loan_amount': 'Avg Loan Amount',
            'risk_score': 'Avg Risk Score'
        })
        
        loan_type_summary['Approval Rate %'] = (loan_type_summary['Approved'] / loan_type_summary['Total Applications'] * 100).round(1)
        loan_type_summary = loan_type_summary.sort_values('Total Applications', ascending=False)
        
        # Display top loan types
        col_summary = st.columns(min(4, len(loan_type_summary)))
        for i, (loan_type, row) in enumerate(loan_type_summary.head(4).iterrows()):
            with col_summary[i]:
                st.markdown(f"""
                <div class='metric-card' style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);'>
                    <h4 style='margin: 0;'>{loan_type[:15]}</h4>
                    <h2 style='margin: 0.5rem 0;'>{int(row['Total Applications'])}</h2>
                    <p style='margin: 0;'>✅ {int(row['Approved'])} Approved</p>
                    <p style='margin: 0; font-size: 1.1rem;'>{row['Approval Rate %']:.1f}% Success</p>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Detailed table
        with st.expander("📊 View Detailed Loan Type Statistics"):
            styled_summary = loan_type_summary.style.format({
                'Avg Loan Amount': '₹{:.0f}K',
                'Avg Risk Score': '{:.1f}',
                'Approval Rate %': '{:.1f}%'
            }).background_gradient(subset=['Approval Rate %'], cmap='RdYlGn')
            
            st.dataframe(styled_summary, use_container_width=True)
        
        st.divider()

    # ── Enhanced Visualizations ──────────────────────────
    
    # Row 1: Approval Pie + Approval/Rejection Counts
    st.markdown("### 🎯 Decision Distribution Analysis")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("📊 Approval vs Rejection Ratio")
        fig, ax = plt.subplots(figsize=(6, 6))
        
        # Enhanced pie chart
        colors = ['#2ecc71', '#e74c3c']
        explode = (0.05, 0.05)
        wedges, texts, autotexts = ax.pie(
            [approved, rejected],
            labels=['Approved', 'Rejected'],
            autopct='%1.1f%%',
            colors=colors,
            startangle=90,
            explode=explode,
            shadow=True,
            textprops={'fontsize': 12, 'weight': 'bold'}
        )
        
        # Make percentage text white
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontsize(14)
        
        ax.set_title("Decision Distribution", fontsize=16, fontweight='bold', pad=20)
        st.pyplot(fig)
        plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("📈 Approval Count Comparison")
        fig, ax = plt.subplots(figsize=(6, 6))
        
        decisions = ['Approved', 'Rejected']
        counts = [approved, rejected]
        colors_bar = ['#2ecc71', '#e74c3c']
        
        bars = ax.bar(decisions, counts, color=colors_bar, alpha=0.8, edgecolor='white', linewidth=3)
        ax.set_ylabel('Count', fontsize=12, fontweight='bold')
        ax.set_title('Loan Decisions Count', fontsize=16, fontweight='bold', pad=20)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}',
                   ha='center', va='bottom', fontsize=14, fontweight='bold')
        
        st.pyplot(fig)
        plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    # Row 2: Risk Distribution + Credit Score Distribution
    st.markdown("### 📊 Risk & Credit Analysis")
    col3, col4 = st.columns(2)

    with col3:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("⚠️ Risk Score Distribution")
        fig, ax = plt.subplots(figsize=(7, 5))
        
        # Enhanced histogram with color zones
        n, bins, patches = ax.hist(df["risk_score"], bins=20, edgecolor='white', linewidth=1.5)
        
        # Color code the bars
        for i, patch in enumerate(patches):
            bin_center = (bins[i] + bins[i+1]) / 2
            if bin_center < 40:
                patch.set_facecolor('#2ecc71')
            elif bin_center < 70:
                patch.set_facecolor('#f39c12')
            else:
                patch.set_facecolor('#e74c3c')
        
        ax.axvline(40, color='#e67e22', linestyle='--', linewidth=2, label='Medium Risk (40)', alpha=0.7)
        ax.axvline(70, color='#e74c3c', linestyle='--', linewidth=2, label='High Risk (70)', alpha=0.7)
        ax.set_xlabel("Risk Score", fontsize=12, fontweight='bold')
        ax.set_ylabel("Frequency", fontsize=12, fontweight='bold')
        ax.set_title("Risk Score Distribution", fontsize=14, fontweight='bold', pad=15)
        ax.legend(fontsize=9)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        st.pyplot(fig)
        plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    with col4:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("💳 Credit History Distribution")
        
        if "credit_history" in df.columns:
            fig, ax = plt.subplots(figsize=(7, 5))
            
            # Process credit history data
            credit_counts = df["credit_history"].value_counts().sort_index()
            
            # Create better labels
            labels = []
            for val in credit_counts.index:
                try:
                    val_float = float(val)
                    if val_float >= 700:
                        labels.append(f"Excellent\n({int(val_float)}+)")
                    elif val_float >= 650:
                        labels.append(f"Good\n({int(val_float)})")
                    elif val_float >= 600:
                        labels.append(f"Fair\n({int(val_float)})")
                    else:
                        labels.append(f"Poor\n({int(val_float)})")
                except:
                    labels.append(str(val))
            
            colors_credit = ['#e74c3c' if float(v) < 650 else '#f39c12' if float(v) < 700 else '#2ecc71' 
                           for v in credit_counts.index]
            
            bars = ax.bar(labels, credit_counts.values, color=colors_credit, alpha=0.8, 
                         edgecolor='white', linewidth=2)
            ax.set_ylabel('Count', fontsize=12, fontweight='bold')
            ax.set_title('Credit Score Categories', fontsize=14, fontweight='bold', pad=15)
            ax.grid(axis='y', alpha=0.3, linestyle='--')
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{int(height)}',
                       ha='center', va='bottom', fontsize=11, fontweight='bold')
            
            st.pyplot(fig)
            plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    # Row 3: Income vs Loan Amount Scatter
    st.markdown("### 💰 Financial Analysis")
    
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    st.subheader("💵 Income vs Loan Amount Analysis")
    fig, ax = plt.subplots(figsize=(14, 6))
    
    # Enhanced scatter plot
    for result, color, marker in [("Approved", "#2ecc71", "o"), ("Rejected", "#e74c3c", "X")]:
        subset = df[df["prediction"] == result]
        ax.scatter(subset["applicant_income"], subset["loan_amount"],
                   alpha=0.7, color=color, label=result, s=100, 
                   marker=marker, edgecolors='white', linewidth=1.5)
    
    ax.set_xlabel("Applicant Monthly Income (₹)", fontsize=13, fontweight='bold')
    ax.set_ylabel("Loan Amount (₹ in thousands)", fontsize=13, fontweight='bold')
    ax.set_title("Income vs Loan Amount by Decision", fontsize=16, fontweight='bold', pad=20)
    ax.legend(fontsize=12, loc='upper right', framealpha=0.9)
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Add trend line
    z = np.polyfit(df["applicant_income"], df["loan_amount"], 1)
    p = np.poly1d(z)
    ax.plot(df["applicant_income"].sort_values(), 
           p(df["applicant_income"].sort_values()), 
           "b--", alpha=0.5, linewidth=2, label='Trend')
    
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    # Row 4: Loan Type Analysis + Property Area Analysis
    st.markdown("### 🏦 Loan Type & Demographic Analysis")
    col5, col6 = st.columns(2)

    with col5:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("🏦 Approval/Rejection by Loan Type")
        
        if "loan_type" in df.columns and df["loan_type"].notna().sum() > 0:
            # Get loan type statistics
            loan_stats = df.groupby(["loan_type", "prediction"]).size().unstack(fill_value=0)
            
            if "Approved" not in loan_stats.columns:
                loan_stats["Approved"] = 0
            if "Rejected" not in loan_stats.columns:
                loan_stats["Rejected"] = 0
            
            # Sort by total applications
            loan_stats['Total'] = loan_stats['Approved'] + loan_stats['Rejected']
            loan_stats = loan_stats.sort_values('Total', ascending=False).head(10)
            
            loan_labels = [str(lt)[:20] for lt in loan_stats.index]
            approved_vals = loan_stats["Approved"].values
            rejected_vals = loan_stats["Rejected"].values
            
            x = np.arange(len(loan_labels))
            width = 0.35
            
            fig, ax = plt.subplots(figsize=(10, 6))
            bars1 = ax.barh(x + width/2, approved_vals, width, label="Approved", 
                          color="#2ecc71", edgecolor="white", linewidth=2)
            bars2 = ax.barh(x - width/2, rejected_vals, width, label="Rejected", 
                          color="#e74c3c", edgecolor="white", linewidth=2)
            
            ax.set_yticks(x)
            ax.set_yticklabels(loan_labels)
            ax.set_xlabel("Number of Applications", fontsize=12, fontweight='bold')
            ax.set_title("Loan Approvals/Rejections by Type", fontsize=14, fontweight='bold', pad=15)
            ax.legend(fontsize=10)
            ax.grid(axis='x', alpha=0.3, linestyle='--')
            
            # Add value labels
            for bars in [bars1, bars2]:
                for bar in bars:
                    width_val = bar.get_width()
                    if width_val > 0:
                        ax.text(width_val, bar.get_y() + bar.get_height()/2.,
                               f'{int(width_val)}',
                               ha='left', va='center', fontsize=9, fontweight='bold')
            
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("No loan type data available yet.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col6:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("📊 Loan Type Distribution")
        
        if "loan_type" in df.columns and df["loan_type"].notna().sum() > 0:
            loan_type_counts = df["loan_type"].value_counts().head(8)
            
            fig, ax = plt.subplots(figsize=(8, 6))
            
            colors_pie = ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#4facfe', 
                         '#00f2fe', '#2ecc71', '#f39c12'][:len(loan_type_counts)]
            
            wedges, texts, autotexts = ax.pie(
                loan_type_counts.values,
                labels=[str(lt)[:15] for lt in loan_type_counts.index],
                autopct='%1.1f%%',
                colors=colors_pie,
                startangle=90,
                textprops={'fontsize': 10, 'weight': 'bold'}
            )
            
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontsize(11)
            
            ax.set_title("Distribution of Loan Types", fontsize=14, fontweight='bold', pad=20)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("No loan type data available yet.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    # Row 5: Loan Type Success Rate + Approval Rate by Loan Type
    st.markdown("### 📈 Loan Type Performance Analysis")
    col_loan1, col_loan2 = st.columns(2)

    with col_loan1:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("✅ Approval Rate by Loan Type")
        
        if "loan_type" in df.columns and df["loan_type"].notna().sum() > 0:
            # Calculate approval rate for each loan type
            loan_approval_rate = df.groupby("loan_type").apply(
                lambda x: (x["prediction"] == "Approved").sum() / len(x) * 100
            ).reset_index(name='approval_rate')
            
            loan_approval_rate = loan_approval_rate.sort_values('approval_rate', ascending=True).tail(10)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            
            bars = ax.barh(range(len(loan_approval_rate)), loan_approval_rate['approval_rate'],
                          color=['#2ecc71' if rate > 50 else '#e74c3c' for rate in loan_approval_rate['approval_rate']],
                          alpha=0.8, edgecolor='white', linewidth=2)
            
            ax.set_yticks(range(len(loan_approval_rate)))
            ax.set_yticklabels([str(lt)[:25] for lt in loan_approval_rate['loan_type']])
            ax.set_xlabel("Approval Rate (%)", fontsize=12, fontweight='bold')
            ax.set_title("Success Rate by Loan Type", fontsize=14, fontweight='bold', pad=15)
            ax.axvline(50, color='gray', linestyle='--', linewidth=1, alpha=0.5)
            ax.grid(axis='x', alpha=0.3, linestyle='--')
            
            # Add percentage labels
            for i, (bar, rate) in enumerate(zip(bars, loan_approval_rate['approval_rate'])):
                ax.text(rate + 1, bar.get_y() + bar.get_height()/2.,
                       f'{rate:.1f}%',
                       ha='left', va='center', fontsize=9, fontweight='bold')
            
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("No loan type data available yet.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_loan2:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("💰 Average Loan Amount by Type")
        
        if "loan_type" in df.columns and df["loan_type"].notna().sum() > 0:
            avg_loan_by_type = df.groupby("loan_type")["loan_amount"].mean().reset_index()
            avg_loan_by_type = avg_loan_by_type.sort_values('loan_amount', ascending=False).head(10)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            
            bars = ax.bar(range(len(avg_loan_by_type)), avg_loan_by_type['loan_amount'],
                         color=['#667eea', '#764ba2', '#f093fb', '#4facfe', '#2ecc71'][:len(avg_loan_by_type)],
                         alpha=0.8, edgecolor='white', linewidth=2)
            
            ax.set_xticks(range(len(avg_loan_by_type)))
            ax.set_xticklabels([str(lt)[:15] for lt in avg_loan_by_type['loan_type']], 
                              rotation=45, ha='right')
            ax.set_ylabel("Average Loan Amount (₹ thousands)", fontsize=12, fontweight='bold')
            ax.set_title("Avg Loan Amount by Type", fontsize=14, fontweight='bold', pad=15)
            ax.grid(axis='y', alpha=0.3, linestyle='--')
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'₹{height:.0f}K',
                       ha='center', va='bottom', fontsize=9, fontweight='bold')
            
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("No loan type data available yet.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    # Row 6: Property Area Analysis + Education Analysis
    st.markdown("### 🏘️ Demographic & Education Insights")
    col_demo1, col_demo2 = st.columns(2)

    with col5:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("🏠 Approval Rate by Property Area")
        
        if "property_area" in df.columns:
            area_stats = df.groupby(["property_area", "prediction"]).size().unstack(fill_value=0)
            if "Approved" not in area_stats.columns:
                area_stats["Approved"] = 0
            if "Rejected" not in area_stats.columns:
                area_stats["Rejected"] = 0

            # Extract area names (take first word before hyphen/space)
            area_labels = [str(area).split('-')[0].split(' ')[0] for area in area_stats.index]
            approved_vals = area_stats.get("Approved", pd.Series([0]*len(area_stats), index=area_stats.index)).values
            rejected_vals = area_stats.get("Rejected", pd.Series([0]*len(area_stats), index=area_stats.index)).values
            
            x = np.arange(len(area_labels))
            width = 0.35
            
            fig, ax = plt.subplots(figsize=(7, 5))
            bars1 = ax.bar(x - width/2, approved_vals, width, label="Approved", 
                          color="#2ecc71", edgecolor="white", linewidth=2)
            bars2 = ax.bar(x + width/2, rejected_vals, width, label="Rejected", 
                          color="#e74c3c", edgecolor="white", linewidth=2)
            
            ax.set_xticks(x)
            ax.set_xticklabels(area_labels, rotation=15)
            ax.set_xlabel("Property Area", fontsize=12, fontweight='bold')
            ax.set_ylabel("Count", fontsize=12, fontweight='bold')
            ax.set_title("Decisions by Property Area", fontsize=14, fontweight='bold', pad=15)
            ax.legend(fontsize=10)
            ax.grid(axis='y', alpha=0.3, linestyle='--')
            
            # Add value labels
            for bars in [bars1, bars2]:
                for bar in bars:
                    height = bar.get_height()
                    if height > 0:
                        ax.text(bar.get_x() + bar.get_width()/2., height,
                               f'{int(height)}',
                               ha='center', va='bottom', fontsize=9, fontweight='bold')
            
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_demo2:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("🎓 Approval Probability by Education")
        
        if "education" in df.columns:
            edu_avg = df.groupby("education")["probability"].mean().reset_index()
            edu_count = df.groupby("education").size().reset_index(name='count')
            
            fig, ax = plt.subplots(figsize=(7, 5))
            
            # Shorten education labels
            short_labels = [str(edu)[:15] + "..." if len(str(edu)) > 15 else str(edu) 
                          for edu in edu_avg["education"]]
            
            bars = ax.bar(range(len(edu_avg)), edu_avg["probability"] * 100,
                         color=["#667eea", "#764ba2", "#f093fb", "#4facfe", "#2ecc71"][:len(edu_avg)],
                         alpha=0.8, edgecolor='white', linewidth=2)
            
            ax.set_xticks(range(len(edu_avg)))
            ax.set_xticklabels(short_labels, rotation=45, ha='right')
            ax.set_ylabel("Avg Approval Probability (%)", fontsize=12, fontweight='bold')
            ax.set_title("Approval Rate by Education Level", fontsize=14, fontweight='bold', pad=15)
            ax.grid(axis='y', alpha=0.3, linestyle='--')
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.1f}%',
                       ha='center', va='bottom', fontsize=9, fontweight='bold')
            
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    # Row 5: Loan Amount Distribution + Monthly Trend
    st.markdown("### 📊 Additional Insights")
    col7, col8 = st.columns(2)

    with col7:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("💰 Loan Amount Distribution")
        
        fig, ax = plt.subplots(figsize=(7, 5))
        
        # Box plot for loan amounts by decision
        approved_loans = df[df["prediction"] == "Approved"]["loan_amount"]
        rejected_loans = df[df["prediction"] == "Rejected"]["loan_amount"]
        
        bp = ax.boxplot([approved_loans, rejected_loans], 
                        labels=['Approved', 'Rejected'],
                        patch_artist=True,
                        showmeans=True,
                        meanprops=dict(marker='D', markerfacecolor='yellow', markersize=8))
        
        # Color the boxes
        colors = ['#2ecc71', '#e74c3c']
        for patch, color in zip(bp['boxes'], colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        ax.set_ylabel("Loan Amount (₹ in thousands)", fontsize=12, fontweight='bold')
        ax.set_title("Loan Amount Distribution by Decision", fontsize=14, fontweight='bold', pad=15)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        st.pyplot(fig)
        plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    with col8:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.subheader("⏰ Application Trends Over Time")
        
        if "created_at" in df.columns:
            # Convert to datetime
            df_time = df.copy()
            df_time['date'] = pd.to_datetime(df_time['created_at']).dt.date
            
            daily_counts = df_time.groupby(['date', 'prediction']).size().unstack(fill_value=0)
            
            fig, ax = plt.subplots(figsize=(7, 5))
            
            if 'Approved' in daily_counts.columns:
                ax.plot(daily_counts.index, daily_counts['Approved'], 
                       marker='o', color='#2ecc71', linewidth=2, label='Approved', markersize=8)
            if 'Rejected' in daily_counts.columns:
                ax.plot(daily_counts.index, daily_counts['Rejected'], 
                       marker='X', color='#e74c3c', linewidth=2, label='Rejected', markersize=8)
            
            ax.set_xlabel("Date", fontsize=12, fontweight='bold')
            ax.set_ylabel("Number of Applications", fontsize=12, fontweight='bold')
            ax.set_title("Daily Application Trends", fontsize=14, fontweight='bold', pad=15)
            ax.legend(fontsize=10)
            ax.grid(True, alpha=0.3, linestyle='--')
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            st.pyplot(fig)
            plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    # ── Statistical Summary ───────────────────────────────
    st.markdown("### 📋 Statistical Summary")
    
    col9, col10, col11 = st.columns(3)
    
    with col9:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.markdown("#### 💳 Credit Score Stats")
        if "credit_history" in df.columns:
            credit_scores = df["credit_history"].astype(float)
            st.metric("Average Credit Score", f"{credit_scores.mean():.0f}")
            st.metric("Median Credit Score", f"{credit_scores.median():.0f}")
            st.metric("Min - Max", f"{credit_scores.min():.0f} - {credit_scores.max():.0f}")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col10:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.markdown("#### 💰 Income Statistics")
        st.metric("Average Income", f"₹{avg_income:,.0f}")
        st.metric("Total Income Pool", f"₹{df['applicant_income'].sum():,.0f}")
        st.metric("Income Range", f"₹{df['applicant_income'].min():,.0f} - ₹{df['applicant_income'].max():,.0f}")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col11:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.markdown("#### 🏦 Loan Statistics")
        st.metric("Total Loan Requested", f"₹{df['loan_amount'].sum():,.0f}K")
        st.metric("Average Loan", f"₹{avg_loan:,.0f}K")
        st.metric("Max Loan Amount", f"₹{df['loan_amount'].max():,.0f}K")
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    # ── Recent Predictions Table ───────────────────────────
    st.markdown("### 🕐 Recent Prediction History")
    
    display_cols = ["id", "prediction", "probability", "risk_score",
                   "applicant_income", "loan_amount", "created_at"]
    
    # Check which columns exist
    available_cols = [col for col in display_cols if col in df.columns]
    
    if available_cols:
        recent = df.head(15)[available_cols].copy()
        
        # Format the dataframe for better display
        if "probability" in recent.columns:
            recent["probability"] = recent["probability"].apply(lambda x: f"{x*100:.1f}%")
        if "applicant_income" in recent.columns:
            recent["applicant_income"] = recent["applicant_income"].apply(lambda x: f"₹{x:,.0f}")
        if "loan_amount" in recent.columns:
            recent["loan_amount"] = recent["loan_amount"].apply(lambda x: f"₹{x:,.0f}K")
        
        # Style the dataframe
        def highlight_prediction(row):
            if 'prediction' in row.index:
                if row['prediction'] == 'Approved':
                    return ['background-color: #d5f4e6'] * len(row)
                else:
                    return ['background-color: #fadbd8'] * len(row)
            return [''] * len(row)
        
        st.dataframe(
            recent.reset_index(drop=True).style.apply(highlight_prediction, axis=1),
            use_container_width=True,
            height=400
        )
    
    # Download button
    st.markdown("### 📥 Export Data")
    csv = df.to_csv(index=False)
    st.download_button(
        label="📊 Download Complete Analytics Data (CSV)",
        data=csv,
        file_name=f"loan_analytics_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
        use_container_width=True
    )


# 🚀 Quick Reference Guide - Version 3.0

## 📋 Table of Contents
1. [Getting Started](#getting-started)
2. [New Features Quick Access](#new-features-quick-access)
3. [Credit Score System](#credit-score-system)
4. [Education Options](#education-options)
5. [Property Types](#property-types)
6. [Analytics Guide](#analytics-guide)
7. [Keyboard Shortcuts](#keyboard-shortcuts)
8. [Tips & Tricks](#tips--tricks)

---

## 🎯 Getting Started

### First Time Setup
```bash
# 1. Install dependencies (if not done)
pip install -r requirements.txt

# 2. Train model (if not done)
python train_model.py

# 3. Run application
streamlit run app.py
```

### Login
- **URL**: http://localhost:8501
- **Default Admin**:
  - Username: `admin`
  - Password: `admin123`

---

## ⚡ New Features Quick Access

### Making a Prediction with New Features

1. **Click**: 🔍 Predict (in sidebar)

2. **Enter Personal Info**:
   - Select education from 13 options
   - Choose gender, marital status, dependents

3. **Set Credit Score**:
   - Use slider: 300 (poor) to 850 (excellent)
   - Watch color feedback change in real-time

4. **Choose Property Type**:
   - Select from 9 categories
   - See relevant document type

5. **View Enhanced Results**:
   - Large approval/rejection card
   - 4 metrics: Approval %, Risk, Credit, Education
   - SHAP explanation chart
   - Personalized recommendations

---

## 💳 Credit Score System

### Score Ranges & Colors

| Range | Category | Color | Status |
|-------|----------|-------|--------|
| 300-579 | Poor | 🔴 Red | High Risk |
| 580-669 | Fair | 🟠 Orange | Medium Risk |
| 670-739 | Good | 🔵 Blue | Acceptable |
| 740-799 | Very Good | 🟢 Light Green | Low Risk |
| 800-850 | Excellent | 🌟 Dark Green | Very Low Risk |

### Usage Tips:
- **650+** recommended for better approval chances
- **700+** for best rates
- Slider gives instant feedback
- System auto-maps to model format

---

## 🎓 Education Options

### Complete List (13 Categories)

#### Basic Education
1. **High School** - Secondary education completed
2. **Associate Degree** - 2-year college degree
3. **Diploma/Certificate** - Professional certification

#### Bachelor's Degrees
4. **Bachelor's - Engineering** - B.E., B.Tech
5. **Bachelor's - Business** - BBA, B.Com
6. **Bachelor's - Arts/Science** - BA, BSc
7. **Bachelor's - Other** - Other 4-year degrees

#### Master's Degrees
8. **Master's - MBA** - Business administration
9. **Master's - Engineering** - M.E., M.Tech
10. **Master's - Science** - MSc, MA
11. **Master's - Other** - Other master's degrees

#### Advanced Degrees
12. **Doctorate (PhD)** - Doctoral degree
13. **Professional Degree** - MD, JD, etc.

### Selection Tips:
- Choose your **highest** completed degree
- Affects approval probability
- Saved for analytics

---

## 🏠 Property Types & Documents

### Urban Properties (3 types)

1. **Apartment/Flat**
   - Document: Registry
   - Best for: City dwellers
   
2. **Independent House**
   - Document: Sale Deed
   - Best for: Standalone homes
   
3. **Commercial Property**
   - Document: Lease
   - Best for: Business properties

### Semiurban Properties (3 types)

4. **Villa**
   - Document: Title Deed
   - Best for: Luxury homes
   
5. **Residential Plot**
   - Document: Registry
   - Best for: Land purchases
   
6. **Farm House**
   - Document: Land Records
   - Best for: Rural retreats

### Rural Properties (3 types)

7. **Agricultural Land**
   - Document: 7/12 Extract
   - Best for: Farming
   
8. **Residential Property**
   - Document: Sale Deed
   - Best for: Village homes
   
9. **Inherited Property**
   - Document: Succession Certificate
   - Best for: Family transfers

### Selection Tips:
- Choose matching your actual property
- Document type helps with verification
- Affects property area analytics

---

## 📊 Analytics Guide

### Dashboard Layout

#### Section 1: KPI Cards (Top)
- Total Applications
- Approved Count
- Rejected Count
- Approval Rate
- Avg Risk Score
- Avg Loan Amount

#### Section 2: Decision Analysis
- **Left**: Pie chart (Approval vs Rejection)
- **Right**: Bar chart comparison

#### Section 3: Risk & Credit
- **Left**: Risk score distribution (color zones)
- **Right**: Credit score categories

#### Section 4: Financial Analysis
- **Full Width**: Income vs Loan scatter plot

#### Section 5: Demographics
- **Left**: Property area analysis
- **Right**: Education probability

#### Section 6: Additional Insights
- **Left**: Loan amount box plot
- **Right**: Time series trends

#### Section 7: Statistics
- Credit score stats
- Income statistics
- Loan statistics

#### Section 8: History & Export
- Recent 15 predictions (color-coded)
- CSV export button

### How to Read Charts

#### Pie Chart:
- Green slice = Approved
- Red slice = Rejected
- Percentages shown

#### Risk Histogram:
- Green bars (0-40) = Low risk
- Yellow bars (40-70) = Medium risk
- Red bars (70-100) = High risk

#### Scatter Plot:
- Green circles = Approved applications
- Red X's = Rejected applications
- Blue line = Trend

#### Box Plot:
- Box = Middle 50% of data
- Line in box = Median
- Whiskers = Range
- Yellow diamond = Mean

---

## ⌨️ Keyboard Shortcuts

### Navigation
- `Tab` - Move between fields
- `Shift + Tab` - Move backwards
- `Enter` - Submit form

### Sidebar
- Click navigation items to switch pages

### Forms
- Use dropdowns for selections
- Slider for credit score (drag or click)
- Number inputs support up/down arrows

---

## 💡 Tips & Tricks

### For Better Approvals:
1. ✅ Credit score 700+
2. ✅ Graduate education
3. ✅ Stable employment (not self-employed)
4. ✅ Good debt-to-income ratio (<40%)
5. ✅ Include co-applicant income
6. ✅ Married status helps
7. ✅ Good credit history

### For Better Analytics:
1. 📊 Make multiple predictions first
2. 📅 Check daily for trends
3. 💾 Export data regularly
4. 🎯 Compare different scenarios
5. 📈 Monitor approval rates

### Interface Tips:
1. 🎨 Hover over cards for effects
2. 📱 Works on mobile too
3. 🔄 Refresh browser if issues
4. 💾 Data saves automatically
5. 🎯 Use filters in history

### Professional Use:
1. 📋 Document decisions
2. 📊 Regular analytics reviews
3. 💼 Export for reports
4. 🎯 Track approval trends
5. 📈 Monitor risk patterns

---

## 🔧 Common Tasks

### Task: Make a Prediction
```
1. Navigate to 🔍 Predict
2. Fill all fields (11 total)
3. Click "🚀 Predict Loan Approval"
4. Review results and SHAP chart
5. Check recommendations
6. Saved automatically
```

### Task: Bulk Predictions
```
1. Navigate to 📊 Bulk Predict
2. Download CSV template
3. Fill with applicant data
4. Upload completed CSV
5. Process and download results
```

### Task: View History
```
1. Navigate to 📋 History
2. Filter by criteria
3. Sort by columns
4. Download as CSV
5. Clear filters to reset
```

### Task: Analyze Trends
```
1. Navigate to 📈 Analytics
2. View KPI dashboard
3. Scroll through 10+ charts
4. Check statistical summaries
5. Export data if needed
```

### Task: Change Password
```
1. Navigate to 👤 Profile
2. Enter new password
3. Confirm password
4. Click "Change Password"
5. Success confirmation
```

---

## 📱 Mobile Usage

### Optimizations:
- Responsive layout
- Touch-friendly buttons
- Scrollable charts
- Collapsible sections
- Portrait/landscape support

### Best Practices:
- Use in landscape for charts
- Zoom for details
- Scroll slowly through forms
- Use native keyboard

---

## 🎨 Customization

### Color Preferences:
- System uses color-coding
- Green = Positive
- Red = Negative
- Orange = Warning
- Blue = Information

### Data Display:
- Currency formatted (₹)
- Percentages with decimals
- Dates in YYYY-MM-DD
- Numbers with commas

---

## 🆘 Quick Troubleshooting

### Issue: Model not loaded
```
Solution: Run "python train_model.py"
```

### Issue: Page not loading
```
Solution: Refresh browser (Ctrl+R or Cmd+R)
```

### Issue: Form not submitting
```
Solution: Check all required fields are filled
```

### Issue: Charts not showing
```
Solution: Clear cache and refresh
```

### Issue: Data not saving
```
Solution: Check database connection, restart app
```

---

## 📞 Getting Help

### Resources:
1. **README.md** - Complete documentation
2. **ENHANCEMENTS_v3.md** - New features guide
3. **FEATURES.md** - Feature list
4. **This file** - Quick reference

### Support Checklist:
- ✅ Check documentation
- ✅ Review error messages
- ✅ Check browser console
- ✅ Verify database connection
- ✅ Restart application

---

## 🎓 Learning Path

### Beginner (Day 1):
1. Make first prediction
2. View result and SHAP chart
3. Check history page
4. Explore home page

### Intermediate (Week 1):
1. Use all 13 education options
2. Try different credit scores
3. Explore all property types
4. Make bulk predictions

### Advanced (Month 1):
1. Master analytics dashboard
2. Export and analyze data
3. Track approval trends
4. Use recommendations
5. Optimize predictions

---

## 🎯 Best Practices

### Data Entry:
- ✅ Double-check all fields
- ✅ Use realistic values
- ✅ Match property to location
- ✅ Include co-applicant if available

### Analysis:
- ✅ Review SHAP charts carefully
- ✅ Consider recommendations
- ✅ Compare similar cases
- ✅ Track patterns over time

### Professional Use:
- ✅ Document decisions
- ✅ Maintain audit trail
- ✅ Regular data exports
- ✅ Quarterly reviews
- ✅ Update documentation

---

## 📊 Data Fields Summary

### Personal (5 fields):
- Gender, Married, Dependents, Education, Employment

### Financial (4 fields):
- Applicant Income, Co-applicant Income, Loan Amount, Loan Term

### Credit & Property (2 fields):
- Credit Score (300-850), Property Type

### Total: **11 input fields**

---

## 🎉 Quick Wins

### Get Started Fast:
1. ⚡ Use default admin account
2. ⚡ Make test prediction immediately
3. ⚡ View analytics (if data exists)
4. ⚡ Explore all pages
5. ⚡ Read recommendations

### Impress Stakeholders:
1. 🎯 Show modern UI
2. 🎯 Demo SHAP explanations
3. 🎯 Present analytics dashboard
4. 🎯 Export professional reports
5. 🎯 Highlight accuracy metrics

---

**Version 3.0** - Your Quick Reference to AI-Powered Credit Risk Assessment! 📚

# 🚀 Quick Start Guide

Get your Credit Risk Assessment System running in 5 minutes!

---

## Step 1: Install Dependencies

Open terminal/command prompt and navigate to the project directory:



Install required packages:

```bash
pip install -r requirements.txt
```

---

## Step 2: Train the Model

Run the training script (only needed once):

```bash
python train_model.py
```

This will:
- Load the loan dataset from `data/loan_data.csv`
- Train a Random Forest classifier
- Save the model to `models/credit_model.pkl`
- Display accuracy metrics

Expected output:
```
Accuracy: 80%+
Model saved to models/credit_model.pkl
```

---

## Step 3: Launch the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

Or use the launcher:

```bash
python main.py
```

Your browser will automatically open to `http://localhost:8501`

---

## Step 4: Login

### Create New User
1. Click "📝 Register" tab
2. Fill in:
   - Username (3-30 characters)
   - Email address
   - Password (8+ chars, mixed case, number, special char)
3. Click "Create Account"
4. Switch to "🔑 Login" tab and login

---

## Step 5: Make Your First Prediction

1. Navigate to **"🔍 Predict"** page
2. Fill in applicant details:
   - Personal info (gender, marital status, dependents, education)
   - Financial info (income, loan amount, term, credit history)
3. Click **"🚀 Predict Loan Approval"**
4. View the result with SHAP explanation!

---

## 🎯 What to Explore

### For Regular Users:
- **🏠 Home** - Dashboard with statistics
- **🔍 Predict** - Single prediction with AI explanation
- **📊 Bulk Predict** - Upload CSV for batch processing
- **📋 History** - View your past predictions
- **📈 Analytics** - Visual insights from your data
- **👤 Profile** - Update email, change password

### For Admins (admin account):
- **📊 EDA** - Explore the training dataset
- **🛡️ Admin Panel** - 5 comprehensive tabs:
  - Overview
  - User Management
  - All Predictions
  - Advanced Analytics
  - System Settings

---

## 📊 Try Bulk Prediction

1. Go to **"📊 Bulk Predict"**
2. Click **"⬇️ Download Sample CSV"**
3. Open the downloaded file
4. Add more rows with applicant data
5. Upload the file back
6. Click **"🚀 Run Bulk Prediction"**
7. Download results!

---

## 🔧 Troubleshooting

### Model Not Found Error
```bash
python train_model.py
```

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Package Import Errors
```bash
pip install -r requirements.txt --upgrade
```

### Database Issues
Delete `database/credit_risk.db` and restart the app

---

## 📚 Learn More

- Read **README.md** for full documentation
- Check **CHANGELOG.md** for version history
- Explore the code in `pages_app/` directory

---

## 🎓 Features to Try

1. **Change your password** (Profile page)
2. **Make 5 predictions** and view them in History
3. **Download your data** as CSV
4. **Upload a bulk CSV** with 10+ applications
5. **View analytics** to see approval trends
6. **(Admin) Toggle user permissions** in User Management
7. **(Admin) View system analytics** in Advanced Analytics tab

---

## 💡 Tips

- **Risk Score** ranges:
  - 0-40: Low Risk (likely approved)
  - 40-70: Medium Risk
  - 70-100: High Risk (likely rejected)

- **SHAP Values** interpretation:
  - Green bars = feature pushes toward approval
  - Red bars = feature pushes toward rejection
  - Longer bars = stronger impact

- **Credit History** is usually the most important factor

---

## ✅ Success Checklist

- [ ] Dependencies installed
- [ ] Model trained successfully
- [ ] App launched and accessible
- [ ] Logged in (admin or new user)
- [ ] Made at least one prediction
- [ ] Viewed SHAP explanation
- [ ] Explored history and analytics
- [ ] (Optional) Tried bulk prediction
- [ ] (Admin) Explored admin panel

---

**Need Help?** Check README.md or review error messages in terminal

**Ready to Deploy?** Consider Streamlit Cloud, AWS, or Heroku for hosting

---

Made with ❤️ - Happy Predicting! 🏦

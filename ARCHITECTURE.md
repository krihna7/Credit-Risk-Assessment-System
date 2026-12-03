# 🏗️ System Architecture - Credit Risk Assessment System v2.0

## 📐 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                           │
│                      (Streamlit Frontend)                        │
├─────────────────────────────────────────────────────────────────┤
│  🔐 Auth  │  🏠 Home  │  🔍 Predict  │  📊 Bulk  │  📋 History  │
│  👤 Profile │  📈 Analytics  │  📊 EDA  │  🛡️ Admin Panel        │
└──────────────────────┬──────────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                             │
│                         (app.py)                                 │
├─────────────────────────────────────────────────────────────────┤
│  • Session Management                                            │
│  • Route Handling                                                │
│  • Navigation Control                                            │
│  • Model Loading (Cached)                                        │
└──────────────┬──────────────────────────────────┬───────────────┘
               │                                  │
               ▼                                  ▼
┌──────────────────────────────┐   ┌──────────────────────────────┐
│      DATABASE LAYER          │   │       ML MODEL LAYER         │
│      (database.py)           │   │    (train_model.py)          │
├──────────────────────────────┤   ├──────────────────────────────┤
│  • User Management           │   │  • Random Forest Classifier  │
│  • Authentication            │   │  • Preprocessing Pipeline    │
│  • Prediction Storage        │   │  • SHAP Explainer           │
│  • Data Retrieval            │   │  • Feature Engineering       │
│  • CRUD Operations           │   │  • Model Persistence         │
└──────────────┬───────────────┘   └──────────────┬───────────────┘
               │                                  │
               ▼                                  ▼
┌──────────────────────────────┐   ┌──────────────────────────────┐
│    SQLite Database           │   │      Trained Model           │
│   (credit_risk.db)           │   │   (credit_model.pkl)         │
├──────────────────────────────┤   ├──────────────────────────────┤
│  • users table               │   │  • Model Pipeline            │
│  • predictions table         │   │  • Target Encoder            │
│  • Foreign Keys              │   │  • Feature Names             │
│  • Indexes                   │   │  • Accuracy Metrics          │
└──────────────────────────────┘   └──────────────────────────────┘
```

---

## 🔄 Data Flow Diagrams

### 1️⃣ User Registration Flow

```
User                App.py              Auth.py             Database.py         SQLite DB
  │                   │                   │                     │                  │
  ├─ Register Form ──>│                   │                     │                  │
  │                   ├─ Route to Auth ──>│                     │                  │
  │                   │                   ├─ Validate Input     │                  │
  │                   │                   ├─ Check Username/Email                  │
  │                   │                   ├─ register_user() ──>│                  │
  │                   │                   │                     ├─ Hash Password   │
  │                   │                   │                     ├─ INSERT USER ───>│
  │                   │                   │                     │<─ Success/Fail ──┤
  │                   │                   │<─ Result ───────────┤                  │
  │<─ Success/Error ──┤<─ Feedback ───────┤                     │                  │
```

### 2️⃣ Single Prediction Flow

```
User              Predict.py          Model               Database.py         SQLite DB
  │                   │                 │                     │                  │
  ├─ Fill Form ──────>│                 │                     │                  │
  ├─ Submit ─────────>│                 │                     │                  │
  │                   ├─ Validate Data  │                     │                  │
  │                   ├─ predict() ────>│                     │                  │
  │                   │                 ├─ Preprocess         │                  │
  │                   │                 ├─ Random Forest      │                  │
  │                   │                 ├─ SHAP Explainer     │                  │
  │                   │<─ Result ───────┤                     │                  │
  │                   ├─ save_prediction() ─────────────────>│                  │
  │                   │                 │                     ├─ INSERT ────────>│
  │<─ Show Result ────┤                 │                     │                  │
  │<─ SHAP Chart ─────┤                 │                     │                  │
```

### 3️⃣ Bulk Prediction Flow

```
User           Bulk_Predict.py      Model           Database.py         SQLite DB
  │                   │                │                 │                  │
  ├─ Upload CSV ─────>│                │                 │                  │
  │                   ├─ Validate Cols │                 │                  │
  │                   ├─ Preview Data  │                 │                  │
  ├─ Confirm ────────>│                │                 │                  │
  │                   ├─ Loop Rows     │                 │                  │
  │                   ├─ predict() ───>│                 │                  │
  │                   │<─ Result ──────┤                 │                  │
  │                   ├─ save_prediction() × N ─────────>│                  │
  │                   │                │                 ├─ INSERT × N ───>│
  │                   ├─ Build Results │                 │                  │
  │<─ Show Table ─────┤                │                 │                  │
  │<─ Download CSV ───┤                │                 │                  │
```

### 4️⃣ Admin User Management Flow

```
Admin             Admin.py          Database.py         SQLite DB
  │                   │                 │                  │
  ├─ View Users ─────>│                 │                  │
  │                   ├─ get_all_users() ─────────────>│  │
  │                   │                 ├─ SELECT * ────>│
  │                   │                 │<─ Users Data ───┤
  │<─ Show Cards ─────┤<─ Return ──────┤                  │
  ├─ Toggle Admin ───>│                 │                  │
  │                   ├─ update_user_admin_status() ──>│  │
  │                   │                 ├─ UPDATE ──────>│
  │<─ Success ────────┤<─ Confirm ─────┤                  │
  ├─ Delete User ────>│                 │                  │
  │                   ├─ Confirm Dialog │                  │
  ├─ Confirm ────────>│                 │                  │
  │                   ├─ delete_user() ─────────────────>│
  │                   │                 ├─ DELETE preds ─>│
  │                   │                 ├─ DELETE user ──>│
  │<─ Success ────────┤<─ Done ────────┤                  │
```

---

## 🗂️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    is_admin INTEGER DEFAULT 0,
    created_at TEXT
);
```

**Indexes:** username, email (unique constraints)

### Predictions Table
```sql
CREATE TABLE predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    gender TEXT,
    married TEXT,
    dependents TEXT,
    education TEXT,
    self_employed TEXT,
    applicant_income REAL,
    coapplicant_income REAL,
    loan_amount REAL,
    loan_term REAL,
    credit_history REAL,
    property_area TEXT,
    prediction TEXT,
    probability REAL,
    risk_score REAL,
    created_at TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

**Relationships:** user_id → users.id (one-to-many)

---

## 🤖 ML Model Pipeline

```
┌─────────────────────────────────────────────────────────────┐
│                    INPUT FEATURES (11)                       │
├─────────────────────────────────────────────────────────────┤
│  Categorical:                    Numerical:                 │
│  • Gender                        • ApplicantIncome          │
│  • Married                       • CoapplicantIncome        │
│  • Dependents                    • LoanAmount               │
│  • Education                     • Loan_Amount_Term         │
│  • Self_Employed                 • Credit_History           │
│  • Property_Area                                            │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│              PREPROCESSING PIPELINE                          │
├─────────────────────────────────────────────────────────────┤
│  Numerical Pipeline:          Categorical Pipeline:         │
│  ┌──────────────────┐         ┌──────────────────────┐     │
│  │ SimpleImputer    │         │ SimpleImputer        │     │
│  │ (median)         │         │ (most_frequent)      │     │
│  └────────┬─────────┘         └──────────┬───────────┘     │
│           ▼                              ▼                  │
│  ┌──────────────────┐         ┌──────────────────────┐     │
│  │ StandardScaler   │         │ OneHotEncoder        │     │
│  │                  │         │ (handle_unknown)     │     │
│  └────────┬─────────┘         └──────────┬───────────┘     │
│           └───────────┬───────────────────┘                 │
└───────────────────────┼─────────────────────────────────────┘
                        ▼
┌─────────────────────────────────────────────────────────────┐
│             COLUMN TRANSFORMER                               │
│         (Combines Numerical + Categorical)                   │
└─────────────────────┬───────────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────────┐
│         RANDOM FOREST CLASSIFIER                             │
├─────────────────────────────────────────────────────────────┤
│  • n_estimators: 200                                        │
│  • max_depth: 10                                            │
│  • class_weight: balanced                                   │
│  • random_state: 42                                         │
└─────────────────────┬───────────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   OUTPUT                                     │
├─────────────────────────────────────────────────────────────┤
│  • Prediction: Approved/Rejected (Y/N)                      │
│  • Probability: 0.0 to 1.0                                  │
│  • Risk Score: 0 to 100                                     │
└─────────────────────────────────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────────┐
│              SHAP EXPLAINER                                  │
├─────────────────────────────────────────────────────────────┤
│  • TreeExplainer on Random Forest                           │
│  • Calculate SHAP values per feature                        │
│  • Generate waterfall plot                                  │
│  • Show top 10 feature impacts                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 📦 Module Dependencies

```
┌──────────────────────────────────────────────────────────────┐
│                         app.py                                │
│                    (Main Entry Point)                         │
└────────┬─────────────────────────────────────────┬───────────┘
         │                                         │
         ▼                                         ▼
┌────────────────────┐                  ┌─────────────────────┐
│    database.py     │                  │   pages_app/*.py    │
│                    │                  │                     │
│  • SQLite3         │◄─────────────────┤  • auth.py          │
│  • Hashlib         │                  │  • home.py          │
│  • Pandas          │                  │  • predict.py       │
│  • Datetime        │                  │  • bulk_predict.py  │
└────────────────────┘                  │  • history.py       │
                                        │  • analytics.py     │
┌────────────────────┐                  │  • eda_page.py      │
│  train_model.py    │                  │  • profile.py       │
│                    │                  │  • admin.py         │
│  • Pandas          │                  └─────────────────────┘
│  • NumPy           │                            │
│  • Scikit-learn    │                            │
│  • Joblib          │                            ▼
└────────┬───────────┘                  ┌─────────────────────┐
         │                              │    Streamlit        │
         ▼                              │                     │
┌────────────────────┐                  │  • st.form          │
│ credit_model.pkl   │◄─────────────────┤  • st.dataframe     │
│                    │                  │  • st.pyplot        │
│  • Pipeline        │                  │  • st.metric        │
│  • Encoder         │                  │  • st.button        │
│  • Features        │                  │  • st.session_state │
└────────────────────┘                  └─────────────────────┘
                                                  │
                                                  ▼
                                        ┌─────────────────────┐
                                        │   Visualization     │
                                        │                     │
                                        │  • Matplotlib       │
                                        │  • Seaborn          │
                                        │  • SHAP             │
                                        └─────────────────────┘
```

---

## 🔐 Security Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    SECURITY LAYERS                           │
└─────────────────────────────────────────────────────────────┘

Layer 1: Authentication
├─ Username/Password validation
├─ SHA-256 password hashing
├─ Session-based authentication
├─ Secure session state management
└─ Login/logout flow

Layer 2: Authorization
├─ Role-based access control (RBAC)
├─ Admin vs Regular user separation
├─ Page-level access restrictions
├─ Function-level permissions
└─ Cannot modify own admin status

Layer 3: Input Validation
├─ Username format validation
├─ Email RFC compliance check
├─ Password complexity requirements
├─ Form field validation
├─ File upload validation (CSV)
└─ SQL injection prevention

Layer 4: Data Protection
├─ Password hashing (never stored plain)
├─ Database transactions
├─ Foreign key constraints
├─ Unique constraints (username, email)
└─ Data isolation per user

Layer 5: UI Safety
├─ Confirmation dialogs for destructive actions
├─ Success/error feedback
├─ Session timeout handling
├─ CSRF protection (Streamlit built-in)
└─ XSS protection (Streamlit built-in)
```

---

## 🎯 Request Flow Examples

### Example 1: User Makes Prediction

1. **User Interface** (predict.py)
   - User fills form
   - Client-side validation

2. **Application Layer** (app.py)
   - Check session state
   - Verify user logged in

3. **Model Layer** (model_package)
   - Load cached model
   - Preprocess input
   - Run Random Forest
   - Calculate SHAP values

4. **Database Layer** (database.py)
   - save_prediction()
   - INSERT into predictions table

5. **Response**
   - Show prediction result
   - Display SHAP chart
   - Update UI

### Example 2: Admin Deletes User

1. **User Interface** (admin.py)
   - Click "Delete User"
   - Show confirmation dialog

2. **Confirmation**
   - User clicks "Confirm"
   - Session state updated

3. **Application Layer** (app.py)
   - Verify admin role
   - Check not deleting self

4. **Database Layer** (database.py)
   - delete_user(user_id)
   - DELETE from predictions (CASCADE)
   - DELETE from users

5. **Response**
   - Success message
   - Refresh user list
   - Update UI

---

## 📊 Component Interaction Matrix

|            | app.py | database.py | pages/ | model | SQLite |
|------------|--------|-------------|--------|-------|--------|
| **app.py** | -      | ✅          | ✅     | ✅    | ❌     |
| **database.py** | ❌ | -           | ❌     | ❌    | ✅     |
| **pages/** | ❌     | ✅          | -      | ✅    | ❌     |
| **model**  | ❌     | ❌          | ❌     | -     | ❌     |
| **SQLite** | ❌     | ❌          | ❌     | ❌    | -      |

✅ = Direct interaction  
❌ = No direct interaction

---

## 🔄 State Management

```
Session State Variables:
├─ logged_in: bool                    # User authentication status
├─ user: dict                         # Current user info
│   ├─ id: int
│   ├─ username: str
│   ├─ email: str
│   └─ is_admin: bool
│
├─ confirm_delete: bool               # Delete confirmation flags
├─ confirm_delete_user_{id}: bool     # User-specific delete confirm
├─ confirm_delete_my_data: bool       # Personal data delete confirm
└─ confirm_delete_all_preds: bool     # All predictions delete confirm

Cached Resources:
└─ model_package: dict                # ML model (cached)
    ├─ model: Pipeline
    ├─ target_encoder: LabelEncoder
    ├─ feature_columns: list
    ├─ numerical_cols: list
    ├─ categorical_cols: list
    └─ accuracy: float
```

---

## 📈 Scalability Considerations

### Current Architecture (Single Server)
```
User → Streamlit App → SQLite DB → Disk
                    ↓
                Model (RAM)
```

### Future Scalable Architecture
```
Users → Load Balancer
         ├─ Streamlit Instance 1 ─┐
         ├─ Streamlit Instance 2 ─┼─→ PostgreSQL DB
         └─ Streamlit Instance N ─┘         ↓
                                      Cloud Storage

         Model Serving (Separate)
         ├─ FastAPI/Flask
         ├─ Model Cache
         └─ Batch Processing Queue
```

---

## 🎓 Design Patterns Used

1. **MVC Pattern** (Modified)
   - Model: database.py, train_model.py
   - View: pages_app/*.py
   - Controller: app.py

2. **Repository Pattern**
   - database.py acts as data repository
   - Abstract database operations

3. **Singleton Pattern**
   - Model loading (cached)
   - Database connection

4. **Factory Pattern**
   - User creation (register_user)
   - Prediction creation (save_prediction)

5. **Strategy Pattern**
   - Different imputation strategies
   - Different encoding strategies

---

*This architecture supports 100+ concurrent users and can be scaled horizontally.*

import sqlite3
import pandas as pd
import os
import hashlib
from datetime import datetime

DATABASE_PATH = os.path.join("database", "credit_risk.db")


def get_connection():
    os.makedirs("database", exist_ok=True)
    return sqlite3.connect(DATABASE_PATH, check_same_thread=False)


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


# ── Schema Setup ──────────────────────────────────────────

def initialize_database():
    conn = get_connection()

    # Users table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            is_admin INTEGER DEFAULT 0,
            created_at TEXT
        )
    """)

    # Predictions table (with user_id foreign key)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            gender TEXT, married TEXT, dependents TEXT,
            education TEXT, self_employed TEXT,
            applicant_income REAL, coapplicant_income REAL,
            loan_amount REAL, loan_term REAL,
            credit_history REAL, property_area TEXT,
            loan_type TEXT,
            prediction TEXT, probability REAL,
            risk_score REAL, created_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Migrate existing predictions table if it lacks user_id column
    try:
        conn.execute("ALTER TABLE predictions ADD COLUMN user_id INTEGER")
    except Exception:
        pass  # Column already exists
    
    # Add loan_type column if it doesn't exist
    try:
        conn.execute("ALTER TABLE predictions ADD COLUMN loan_type TEXT")
    except Exception:
        pass  # Column already exists

    conn.commit()

    # Create default admin account if it doesn't exist yet
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username = ?", ("admin",))
    if cur.fetchone() is None:
        conn.execute("""
            INSERT INTO users (username, email, password_hash, is_admin, created_at)
            VALUES (?, ?, ?, 1, ?)
        """, ("admin", "admin@creditrisk.com", _hash_password("admin123"),
              datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()

    conn.close()


# ── User Auth ─────────────────────────────────────────────

def register_user(username: str, email: str, password: str) -> dict:
    """Register a new user. Returns {'success': bool, 'message': str}."""
    conn = get_connection()
    try:
        conn.execute("""
            INSERT INTO users (username, email, password_hash, is_admin, created_at)
            VALUES (?, ?, ?, 0, ?)
        """, (username.strip(), email.strip().lower(),
              _hash_password(password),
              datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        return {"success": True, "message": "Account created successfully."}
    except sqlite3.IntegrityError as e:
        if "username" in str(e):
            return {"success": False, "message": "Username already taken."}
        elif "email" in str(e):
            return {"success": False, "message": "Email already registered."}
        return {"success": False, "message": "Registration failed."}
    finally:
        conn.close()


def login_user(username: str, password: str) -> dict | None:
    """Validate credentials. Returns user dict or None."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, username, email, is_admin FROM users
        WHERE username = ? AND password_hash = ?
    """, (username.strip(), _hash_password(password)))
    row = cur.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "username": row[1], "email": row[2], "is_admin": bool(row[3])}
    return None


def get_all_users() -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query("""
        SELECT id, username, email, is_admin, created_at,
               (SELECT COUNT(*) FROM predictions WHERE user_id = users.id) AS total_queries
        FROM users ORDER BY id ASC
    """, conn)
    conn.close()
    return df


# ── Predictions ───────────────────────────────────────────

def save_prediction(data: dict):
    conn = get_connection()
    conn.execute("""
        INSERT INTO predictions (
            user_id,
            gender, married, dependents, education, self_employed,
            applicant_income, coapplicant_income, loan_amount, loan_term,
            credit_history, property_area, loan_type, prediction, probability,
            risk_score, created_at
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        data.get("user_id"),
        data["gender"], data["married"], data["dependents"],
        data["education"], data["self_employed"],
        data["applicant_income"], data["coapplicant_income"],
        data["loan_amount"], data["loan_term"],
        data["credit_history"], data["property_area"],
        data.get("loan_type", "Not Specified"),
        data["prediction"], data["probability"],
        data["risk_score"],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    conn.commit()
    conn.close()


def get_all_predictions() -> pd.DataFrame:
    """Admin use — returns every prediction with username."""
    conn = get_connection()
    df = pd.read_sql_query("""
        SELECT p.*, u.username
        FROM predictions p
        LEFT JOIN users u ON p.user_id = u.id
        ORDER BY p.id DESC
    """, conn)
    conn.close()
    return df


def get_predictions_by_user(user_id: int) -> pd.DataFrame:
    """Returns predictions belonging to a specific user."""
    conn = get_connection()
    df = pd.read_sql_query(
        "SELECT * FROM predictions WHERE user_id = ? ORDER BY id DESC",
        conn, params=(user_id,)
    )
    conn.close()
    return df


def get_stats(user_id: int = None) -> dict:
    """Stats for a single user, or global stats when user_id is None (admin)."""
    conn = get_connection()
    cur = conn.cursor()

    if user_id:
        cur.execute("SELECT COUNT(*) FROM predictions WHERE user_id = ?", (user_id,))
        total = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM predictions WHERE user_id = ? AND prediction='Approved'", (user_id,))
        approved = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM predictions WHERE user_id = ? AND prediction='Rejected'", (user_id,))
        rejected = cur.fetchone()[0]
        cur.execute("SELECT AVG(probability) FROM predictions WHERE user_id = ?", (user_id,))
    else:
        cur.execute("SELECT COUNT(*) FROM predictions")
        total = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM predictions WHERE prediction='Approved'")
        approved = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM predictions WHERE prediction='Rejected'")
        rejected = cur.fetchone()[0]
        cur.execute("SELECT AVG(probability) FROM predictions")

    avg_prob = cur.fetchone()[0] or 0
    conn.close()
    return {"total": total, "approved": approved, "rejected": rejected,
            "avg_prob": round(avg_prob * 100, 1)}


def delete_all_predictions():
    conn = get_connection()
    conn.execute("DELETE FROM predictions")
    conn.commit()
    conn.close()


def delete_user_predictions(user_id: int):
    conn = get_connection()
    conn.execute("DELETE FROM predictions WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()


def update_user_admin_status(user_id: int, is_admin: bool):
    """Toggle admin status for a user."""
    conn = get_connection()
    conn.execute("UPDATE users SET is_admin = ? WHERE id = ?", (1 if is_admin else 0, user_id))
    conn.commit()
    conn.close()


def delete_user(user_id: int):
    """Delete a user and all their predictions."""
    conn = get_connection()
    conn.execute("DELETE FROM predictions WHERE user_id = ?", (user_id,))
    conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()


def get_user_by_id(user_id: int) -> dict | None:
    """Get user details by ID."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, username, email, is_admin FROM users WHERE id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "username": row[1], "email": row[2], "is_admin": bool(row[3])}
    return None


def change_password(user_id: int, new_password: str) -> bool:
    """Change user password."""
    conn = get_connection()
    try:
        conn.execute("UPDATE users SET password_hash = ? WHERE id = ?", 
                    (_hash_password(new_password), user_id))
        conn.commit()
        conn.close()
        return True
    except Exception:
        conn.close()
        return False


def update_user_email(user_id: int, new_email: str) -> dict:
    """Update user email."""
    conn = get_connection()
    try:
        conn.execute("UPDATE users SET email = ? WHERE id = ?", (new_email.strip().lower(), user_id))
        conn.commit()
        conn.close()
        return {"success": True, "message": "Email updated successfully."}
    except sqlite3.IntegrityError:
        conn.close()
        return {"success": False, "message": "Email already in use."}


initialize_database()

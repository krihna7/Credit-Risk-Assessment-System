import re
import streamlit as st
from database import register_user, login_user


def _validate_username(username: str) -> str | None:
    """Returns an error message or None if valid."""
    if len(username) < 3:
        return "Username must be at least 3 characters."
    if len(username) > 30:
        return "Username must be 30 characters or fewer."
    if not re.match(r"^[a-zA-Z0-9_]+$", username):
        return "Username can only contain letters, numbers, and underscores."
    return None


def _validate_email(email: str) -> str | None:
    """Basic RFC-style email check."""
    pattern = r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, email):
        return "Enter a valid email address (e.g. user@example.com)."
    return None


def _validate_password(password: str) -> str | None:
    """
    Password rules:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character (!@#$%^&*...)
    """
    if len(password) < 8:
        return "Password must be at least 8 characters."
    if not re.search(r"[A-Z]", password):
        return "Password must contain at least one uppercase letter (A–Z)."
    if not re.search(r"[a-z]", password):
        return "Password must contain at least one lowercase letter (a–z)."
    if not re.search(r"\d", password):
        return "Password must contain at least one number (0–9)."
    if not re.search(r"[!@#$%^&*()\-_=+\[\]{};:'\",.<>?/\\|`~]", password):
        return "Password must contain at least one special character (e.g. !@#$%)."
    return None


def show_auth():
    """Renders the Login / Register page and manages session state."""

    st.markdown("""
        <div style='text-align:center; padding: 2rem 0 1rem 0;'>
            <h1>🏦 Credit Risk Assessment System</h1>
            <p style='color: #888; font-size:1.05rem;'>
                Sign in to your account or create a new one to get started.
            </p>
        </div>
    """, unsafe_allow_html=True)

    col_left, col_center, col_right = st.columns([1, 1.6, 1])

    with col_center:
        tab_login, tab_register = st.tabs(["🔑 Login", "📝 Register"])

        # ── Login Tab ─────────────────────────────────────
        with tab_login:
            with st.form("login_form"):
                st.subheader("Welcome back")
                username = st.text_input("Username", placeholder="Enter your username")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                submitted = st.form_submit_button("Login", use_container_width=True, type="primary")

            if submitted:
                if not username or not password:
                    st.error("Please fill in all fields.")
                else:
                    user = login_user(username, password)
                    if user:
                        st.session_state["user"] = user
                        st.session_state["logged_in"] = True
                        st.success(f"Welcome back, **{user['username']}**! Redirecting…")
                        st.rerun()
                    else:
                        st.error("❌ Invalid username or password.")

        # ── Register Tab ──────────────────────────────────
        with tab_register:
            with st.form("register_form"):
                st.subheader("Create an account")
                new_username = st.text_input("Username", placeholder="3–30 chars, letters/numbers/underscore")
                new_email = st.text_input("Email", placeholder="user@example.com")
                new_password = st.text_input("Password", type="password", placeholder="Min 8 chars, upper+lower+number+special")
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="Repeat your password")
                st.caption("🔒 Password must be 8+ characters with uppercase, lowercase, a number, and a special character.")
                reg_submitted = st.form_submit_button("Create Account", use_container_width=True, type="primary")

            if reg_submitted:
                errors = []

                if not all([new_username, new_email, new_password, confirm_password]):
                    errors.append("Please fill in all fields.")
                else:
                    err = _validate_username(new_username.strip())
                    if err:
                        errors.append(err)

                    err = _validate_email(new_email.strip())
                    if err:
                        errors.append(err)

                    err = _validate_password(new_password)
                    if err:
                        errors.append(err)

                    if new_password != confirm_password:
                        errors.append("Passwords do not match.")

                if errors:
                    for msg in errors:
                        st.error(f"❌ {msg}")
                else:
                    result = register_user(new_username, new_email, new_password)
                    if result["success"]:
                        st.success(f"✅ {result['message']} You can now log in.")
                    else:
                        st.error(f"❌ {result['message']}")
